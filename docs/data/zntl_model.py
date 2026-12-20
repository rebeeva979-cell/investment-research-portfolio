# Reproduced from the author-supplied research, 20 Dec 2026. Illustrative assumptions.
population = 20_000
cash = 194.6  # illustrative 2026-12-31 estimate
shares = 98.265863  # last disclosed 2026-11-04
discount = 0.12
ramp = [0.15, 0.35, 0.60, 0.80, 1, 1, 1, 0.95, 0.85, 0.70]
params = [
    ("Bear", 0.15, 2030, 0.50, 0.24, 75_000, 1.50, 0.20, 75),
    ("Base", 0.35, 2029, 0.60, 0.25, 100_000, 3.50, 0.45, 90),
    ("Bull", 0.55, 2028, 0.75, 0.35, 110_000, 6.00, 0.65, 100),
]

def model(pr, peak_override=None, issue_override=None):
    name, pos, launch, eligible, penetration, price, issue, fail, fixed = pr
    peak = population * eligible * penetration * price / 1e6
    if peak_override is not None:
        peak = peak_override
    if issue_override is not None:
        issue = issue_override
    balance = cash
    balances, fcf = [], []
    for year in range(2027, 2038):
        if year < launch:
            flow = -{2027: 130, 2028: 115, 2029: 100}[year]
        else:
            revenue = peak * ramp[min(year - launch, len(ramp) - 1)]
            flow = 0.70 * revenue - fixed
            if flow > 0:
                flow *= 0.75
        balance += flow
        balances.append(balance)
        fcf.append(flow)
    net_raise = max(0, 30 - min(balances))
    gross_raise = net_raise / 0.95
    post_shares = shares + gross_raise / issue
    pv = sum(flow / (1 + discount)**t for t, flow in enumerate(fcf, 1))
    equity = cash + pv + net_raise / (1 + discount)
    success = max(0, equity / post_shares)
    return dict(name=name, peak=peak, gross_raise=gross_raise,
                post_shares=post_shares, success=success,
                rnpv=pos * success + (1 - pos) * fail)

for scenario in params:
    print(model(scenario))

def reverse_dcf(pr, target):
    lo, hi = 0.0, 5000.0
    for _ in range(90):
        mid = (lo + hi) / 2
        if model(pr, peak_override=mid)["success"] < target:
            lo = mid
        else:
            hi = mid
    return hi

for scenario in params[1:]:
    print(scenario[0], [round(reverse_dcf(scenario, p), 1)
                        for p in (4.26, 7.10, 14.20)])
