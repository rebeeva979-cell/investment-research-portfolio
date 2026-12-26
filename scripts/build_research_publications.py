#!/usr/bin/env python3
"""Publish supplied research snapshots and training files; no live-data refresh."""
from pathlib import Path
from html import escape
import re,shutil,zipfile,xml.etree.ElementTree as ET
import markdown
ROOT=Path(__file__).resolve().parents[1]; DOCS=ROOT/'docs'
URL='https://rebeeva979-cell.github.io/investment-research-portfolio/'
GITHUB='https://github.com/rebeeva979-cell/investment-research-portfolio/tree/main/'
GET='21_GETCOURSE_RESEARCH_2026-12-25'; ZRX='22_ZRX_RESEARCH_2026-12-25'; SMALL='20_SMALLCAP_TENBAGGER_RESEARCH_2026-12-23'; STUDY='23_FINANCIAL_MODELING_STUDY'
NAV=re.search(r'<nav class="nav">.*?</nav>',(DOCS/'index.html').read_text(),re.S).group(0)

def md(path):
    content=markdown.markdown(path.read_text(),extensions=['tables','fenced_code'])
    content=re.sub(r'<(/?)h([1-6])',lambda m:'<'+m[1]+'h'+str(min(int(m[2])+1,6)),content)
    content=content.replace('<table>','<div class="table-wrap"><table>').replace('</table>','</table></div>')
    def link(m):
        value=m[1]
        if value.startswith(('http:','https:','mailto:','#')):return m[0]
        target=(path.parent/value.split('#')[0]).resolve()
        if target.is_relative_to(ROOT):return 'href="'+escape('https://github.com/rebeeva979-cell/investment-research-portfolio/blob/main/'+target.relative_to(ROOT).as_posix(),quote=True)+'"'
        return m[0]
    return re.sub(r'href="([^"]+)"',link,content)

def buttons(items):
    return '<div class="publication-actions">'+''.join('<a class="btn" href="'+escape(h,quote=True)+'">'+escape(label)+'</a>' for h,label in items)+'</div>'

def page(name,title,subtitle,status,body,links):
    description=escape(subtitle,quote=True)
    text=f'''<!doctype html><html lang="ru" data-lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} — Marina Rebeeva</title><meta name="description" content="{description}"><link rel="canonical" href="{URL+name}"><meta name="theme-color" content="#07101c"><link rel="icon" type="image/svg+xml" href="assets/favicon.svg"><meta property="og:type" content="article"><meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{description}"><meta property="og:url" content="{URL+name}"><meta property="og:image" content="{URL}assets/og-cover.png"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{URL}assets/og-cover.png"><link rel="stylesheet" href="assets/style.css"><link rel="stylesheet" href="assets/research-publications.css"></head><body>{NAV}<main class="wrap publication"><header class="publication-head"><p class="eyebrow">RESEARCH LIBRARY · опубликовано 26.12.2026</p><h1>{escape(title)}</h1><p class="lede">{escape(subtitle)}</p><p class="publication-note">{status}</p>{buttons(links)}</header><div class="publication-body">{body}</div><footer class="publication-footer"><a href="index.html#research-library">Все новые материалы</a> · <a href="index.html#contact">Обсудить проект</a></footer></main><script src="assets/app.js"></script></body></html>'''
    (DOCS/name).write_text(text)

def zip_package(src,name):
    target=DOCS/'data/publications'/name;target.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(src.rglob('*')):
            if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc':z.write(p,arcname=src.name+'/'+p.relative_to(src).as_posix())
    return 'data/publications/'+name

files=DOCS/'data/publications';files.mkdir(parents=True,exist_ok=True)
for rel,name in [(GET+'/model/GetCourse_DCF_Workbook.xlsx','GetCourse_DCF_Workbook.xlsx'),(STUDY+'/Financial_AI_Audit_Financial_Model_Template.xlsx','Financial_AI_Audit_Financial_Model_Template.xlsx'),(STUDY+'/Business_Planning_Financial_Modeling_Study_Guide.docx','Business_Planning_Financial_Modeling_Study_Guide.docx'),(SMALL+'/Tenbagger_Research_Report.md','Tenbagger_Research_Report.md')]:shutil.copy2(ROOT/rel,files/name)
getzip=zip_package(ROOT/GET,'GetCourse_Research_2026-12-25.zip');zrxzip=zip_package(ROOT/ZRX,'ZRX_Research_2026-12-25.zip');smallzip=zip_package(ROOT/SMALL,'SmallCap_Tenbagger_Research_2026-12-26.zip');studyzip=zip_package(ROOT/STUDY,'Financial_Modeling_Study_Pack.zip')
getdocs=[('01_Executive_Summary_RU.md','Резюме'),('02_Historical_Financials_RU.md','История'),('03_Group_Structure_RU.md','Структура группы'),('04_DCF_Methodology_RU.md','Метод DCF'),('06_Data_Quality_Log_RU.md','Качество данных'),('05_Source_Register_RU.md','Источники'),('07_Interview_Case_RU.md','Защита кейса')]
contents='<nav class="publication-toc" aria-label="Разделы GetCourse">'+''.join(f'<a href="#part-{i}">{escape(label)}</a>' for i,(_,label) in enumerate(getdocs,1))+'</nav>'
content=contents+''.join(f'<section id="part-{i}">'+md(ROOT/GET/name)+'</section>' for i,(name,_) in enumerate(getdocs,1))
page('getcourse.html','GetCourse — прибыль, деньги и периметр группы','Кейс по качеству прибыли, денежным потокам и связанным компаниям. Срез исследования: 25.12.2026.','Исследовательский черновик. Консолидация и нормализованный FCFF не завершены; итоговая DCF-оценка не рассчитана. Excel — шаблон. Ссылки и исходные статусы сохранены из присланного пакета; новый аудит отчётности при публикации не проводился.',content,[(getzip,'Скачать пакет ZIP'),('data/publications/GetCourse_DCF_Workbook.xlsx','Шаблон DCF · XLSX'),(GITHUB+GET,'Материалы на GitHub')])
page('zrx.html','ZRX / 0x — продукт и доход держателя токена','Разделение использования 0x и экономических прав ZRX. Срез исследования: 25.12.2026.','Предварительный вывод автора: WATCH; денежный поток держателям не установлен. Исходные статусы доказательств сохранены. Это публикация датированного исследования, без нового RPC-аудита и обновления рыночных метрик.',md(ROOT/ZRX/'ZRX_Token_Research_2026-12-25.md'),[(zrxzip,'Скачать пакет ZIP'),(GITHUB+ZRX,'Данные и код на GitHub')])
page('tenbagger.html','Small-Cap & Tenbagger — шесть исследовательских гипотез','COMP, VSEH, ZRX, ROSE, LRC и SBER: спрос, value capture, размытие и обратная оценка.','Полный отчёт: срез 24.12.2026; исходные рыночные ориентиры — 23.12.2026, несинхронные и не текущие котировки. Базовый пакет от 23 декабря сохранён; полный отчёт и дополнения опубликованы отдельными файлами. Балл не является вероятностью 10x.',md(ROOT/SMALL/'Tenbagger_Research_Report.md')+'<section><h2>Дополнительная методика</h2>'+md(ROOT/SMALL/'research/methodology_2026-12-24.md')+md(ROOT/SMALL/'SOURCES_2026-12-24.md')+'</section>',[('tenbagger-screener.html','Открыть интерактивный скринер'),(smallzip,'Скачать полный пакет ZIP'),('data/publications/Tenbagger_Research_Report.md','Отчёт Markdown'),(GITHUB+SMALL,'Исследования на GitHub')])

# Render the supplied DOCX as text/tables; preserve the downloadable original.
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def para(p):return escape(''.join(t.text or '' for t in p.findall('.//w:t',ns)))
with zipfile.ZipFile(ROOT/STUDY/'Business_Planning_Financial_Modeling_Study_Guide.docx') as z:body=ET.fromstring(z.read('word/document.xml')).find('w:body',ns)
parts=[]
for child in body:
    kind=child.tag.rsplit('}',1)[-1]
    if kind=='p':
        text=para(child)
        if not text:continue
        style=child.find('w:pPr/w:pStyle',ns); val=style.get('{'+ns['w']+'}val','') if style is not None else ''
        tag='h2' if val.lower().startswith(('heading','title')) else 'p'; parts.append(f'<{tag}>{text}</{tag}>')
    elif kind=='tbl':
        rows=[]
        for row in child.findall('w:tr',ns):rows.append('<tr>'+''.join('<td>'+('<br>'.join(para(p) for p in cell.findall('w:p',ns)))+'</td>' for cell in row.findall('w:tc',ns))+'</tr>')
        parts.append('<div class="table-wrap"><table>'+''.join(rows)+'</table></div>')
page('financial-modeling.html','Бизнес-планирование и финансовая модель','Учебный комплект: бизнес-модель, P&L, денежный поток, безубыточность и сценарии.','Financial AI Audit — вымышленный учебный бизнес. Все числа являются учебными допущениями. Excel пересчитан при исходных параметрах; в нём нет подтверждённого спроса или результатов реального бизнеса. Задержка оплаты поддерживает 0 или 1 месяц; при неположительном contribution margin помощник безубыточности неприменим.',''.join(parts),[('data/publications/Financial_AI_Audit_Financial_Model_Template.xlsx','Финансовая модель · XLSX'),('data/publications/Business_Planning_Financial_Modeling_Study_Guide.docx','Учебник · DOCX'),(studyzip,'Весь учебный комплект · ZIP'),(GITHUB+STUDY,'Исходные файлы на GitHub')])

# Keep the supplied screener data, while sorting within each currency.
original=(ROOT/SMALL/'tenbagger_screener.html').read_text(); script=re.search(r'<script>(.*?)</script>',original,re.S).group(1)
script=script.replace('rows.sort((a,b)=>a.p-b.p)','rows.sort((a,b)=>a.unit.localeCompare(b.unit)||a.p-b.p)').replace('rows.sort((a,b)=>a.cap-b.cap)','rows.sort((a,b)=>a.unit.localeCompare(b.unit)||a.cap-b.cap)')
controls='''<section class="publication-controls" aria-label="Фильтры скринера"><label>Поиск<input id="q" type="search" placeholder="Тикер, название, тезис"></label><label>Класс актива<select id="type"><option value="all">Все активы</option><option value="equity">Акции</option><option value="token">Токены</option></select></label><label>Сортировка<select id="sort"><option value="order">Порядок исследования</option><option value="price">Валюта → цена</option><option value="cap">Валюта → капитализация</option><option value="name">По названию</option></select></label></section><p class="dim small">Числовая сортировка выполняется внутри одной валюты. Цена единицы не измеряет дешевизну актива.</p><div id="grid" class="publication-grid" aria-live="polite"></div><noscript><p>Для фильтра нужен JavaScript. Все шесть активов доступны в <a href="tenbagger.html">текстовом отчёте</a>.</p></noscript>'''
page('tenbagger-screener.html','Tenbagger Research — интерактивный скринер','Шесть гипотез: поиск, фильтр класса актива, сортировка и Bear / Base / Bull.','Рыночные ориентиры относятся к исходному снимку 23.12.2026. Это не текущие цены и не список покупок. Сценарии являются качественными исследовательскими гипотезами.',controls+'<script>'+script+'</script>',[('tenbagger.html','Читать полный отчёт'),(GITHUB+SMALL,'Данные и методика на GitHub')])
print('Built five research/library pages and four ZIP downloads')
