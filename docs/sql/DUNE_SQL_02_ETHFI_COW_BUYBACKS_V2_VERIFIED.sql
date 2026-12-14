-- ============================================================================
-- DuneSQL (Trino) Query #2 (V2 — VERIFIED): ether.fi (ETHFI) Buyback Safe Flows
-- Fixes 3 bugs found in V1 during Portfolio 2.1 Sprint 1 audit:
--   1. Anchors CoW inflows strictly to Buyback Safe (excludes unrelated retail CoW swaps).
--   2. Anchors Ops/LayerZero/sETHFI outflows strictly FROM Buyback Safe.
--   3. Adds deduplicated hourly prices.usd join + explicit missing_price_rows coverage (no NULL-as-0).
--
-- Chain: Ethereum | Token: ETHFI (18 decimals) 0xFe0c30065B384F05761f15d0CC899D4F9F9Cc0eB
-- Buyback Safe:   0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
-- CoW Settlement: 0x9008D19f58AAbD9eD0D60971565AA8510560ab41
-- sETHFI Staking: 0x86B5780b606940Eb59A062aA85a07959518c0161
-- Ops EOA:        0x9eaC7114D1a1EaBc4732A886795cFD9E6E35843f
-- LZMultiCall:    0xAcdDAC6C77318B615f7F6fB9bb67c6833e9c05f1
-- Grain: 1 row per unique Transfer event (evt_tx_hash, evt_index) -> aggregated daily.
-- ============================================================================

WITH safe_transfers AS (
    -- Step 1: Pull ONLY ETHFI transfers touching the Buyback Safe (partition pruned by evt_block_date)
    SELECT
        evt_block_time,
        DATE_TRUNC('day', evt_block_time) AS day,
        DATE_TRUNC('hour', evt_block_time) AS hour_bucket,
        evt_block_number,
        evt_tx_hash,
        evt_index,
        "from" AS sender,
        "to" AS recipient,
        CAST(value AS DOUBLE) / 1e18 AS amount_ethfi,
        CASE
            WHEN "to" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
                 AND "from" = 0x9008D19f58AAbD9eD0D60971565AA8510560ab41
                THEN 'buyback_from_cow'
            WHEN "to" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
                THEN 'other_inflow_to_safe'
            WHEN "from" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
                 AND "to" = 0x86B5780b606940Eb59A062aA85a07959518c0161
                THEN 'outflow_to_sethfi'
            WHEN "from" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
                 AND "to" = 0x9eaC7114D1a1EaBc4732A886795cFD9E6E35843f
                THEN 'outflow_to_ops_eoa'
            WHEN "from" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
                 AND "to" = 0xAcdDAC6C77318B615f7F6fB9bb67c6833e9c05f1
                THEN 'outflow_to_layerzero'
            WHEN "from" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
                 AND "to" IN (0x000000000000000000000000000000000000dEaD, 0x0000000000000000000000000000000000000000)
                THEN 'outflow_to_burn'
            ELSE 'other_outflow_from_safe'
        END AS flow_class
    FROM erc20_ethereum.evt_Transfer
    WHERE contract_address = 0xFe0c30065B384F05761f15d0CC899D4F9F9Cc0eB
      AND evt_block_date >= DATE '2026-09-01'
      AND (
          "to" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
          OR "from" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
      )
),
hourly_prices AS (
    -- Step 2: Deduplicate hourly ETHFI prices (strictly 1 row per hour to prevent JOIN row explosion)
    SELECT
        DATE_TRUNC('hour', minute) AS hour_bucket,
        AVG(price) AS price_usd
    FROM prices.usd
    WHERE blockchain = 'ethereum'
      AND contract_address = 0xFe0c30065B384F05761f15d0CC899D4F9F9Cc0eB
      AND minute >= TIMESTAMP '2026-09-01 00:00:00'
    GROUP BY 1
),
priced_events AS (
    -- Step 3: Join events with execution-hour USD price (NULL preserved, never replaced with 0)
    SELECT
        s.*,
        p.price_usd,
        s.amount_ethfi * p.price_usd AS amount_usd
    FROM safe_transfers s
    LEFT JOIN hourly_prices p ON s.hour_bucket = p.hour_bucket
)
-- Step 4: Daily summary with explicit USD price coverage
SELECT
    day,
    COUNT(DISTINCT CASE WHEN flow_class = 'buyback_from_cow' THEN evt_tx_hash END) AS cow_buyback_txs,
    ROUND(SUM(CASE WHEN flow_class = 'buyback_from_cow' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_bought_cow,
    ROUND(SUM(CASE WHEN flow_class = 'buyback_from_cow' THEN amount_usd END), 2) AS usd_bought_cow,
    ROUND(SUM(CASE WHEN flow_class = 'outflow_to_sethfi' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_to_sethfi,
    ROUND(SUM(CASE WHEN flow_class = 'outflow_to_ops_eoa' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_to_ops_eoa,
    ROUND(SUM(CASE WHEN flow_class = 'outflow_to_layerzero' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_to_layerzero,
    ROUND(SUM(CASE WHEN flow_class = 'outflow_to_burn' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_burned,
    COUNT(CASE WHEN flow_class = 'buyback_from_cow' AND price_usd IS NULL THEN 1 END) AS missing_price_events
FROM priced_events
GROUP BY 1
ORDER BY day DESC;

-- ============================================================================
-- MANUAL VERIFICATION QUERY (run separately in Dune to sample 10 tx hashes for Etherscan check):
-- ============================================================================
/*
SELECT evt_block_time, evt_block_number, evt_tx_hash, evt_index, "from", "to",
       ROUND(CAST(value AS DOUBLE) / 1e18, 4) AS amount_ethfi
FROM erc20_ethereum.evt_Transfer
WHERE contract_address = 0xFe0c30065B384F05761f15d0CC899D4F9F9Cc0eB
  AND evt_block_date >= DATE '2026-09-01'
  AND "to" = 0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c
  AND "from" = 0x9008D19f58AAbD9eD0D60971565AA8510560ab41
ORDER BY evt_block_time DESC
LIMIT 10;
*/
