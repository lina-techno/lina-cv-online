"""Build the French ATS CV (PDF, DOCX) and its web edition from a shared source."""
from pathlib import Path
from html import escape
import json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ROOT=Path(__file__).parent
name="Lina Tireche"
title="Ingénieure réseaux | Développement full-stack | DevOps"
contacts=[
    ("contact@lina-tireche.tech","mailto:contact@lina-tireche.tech"),
    ("+33 7 74 87 26 32","tel:+33774872632"),
    ("lina-tireche.tech","https://lina-tireche.tech"),
    ("linkedin.com/in/linatir","https://fr.linkedin.com/in/linatir"),
    ("github.com/lina-techno","https://github.com/lina-techno"),
]
profile="Ingénieure réseaux issue de l’USTHB, en master à Sorbonne. Profil technique associant développement d’applications web, conception d’API REST et infrastructures réseau. Intérêt pour le génie logiciel, l’automatisation des déploiements et la qualité du code."
skills=[
    ("Développement web", "HTML5, CSS3, JavaScript, React, Node.js, Express, API REST, PWA."),
    ("Bases de données", "MongoDB ; MySQL et SQLite (projets du portfolio)."),
    ("Réseaux et systèmes", "TCP/IP, IPv4/IPv6, routage, switching, VLAN, DNS, sécurité réseau, Linux."),
    ("DevOps et génie logiciel", "Git, GitHub, Docker, CI/CD, Vercel, UML, architecture logicielle, tests."),
]
education=[
    ("Sorbonne", "Master en cours"),
    ("Université des Sciences et de la Technologie Houari-Boumédiène (USTHB)", "Ingénierie réseaux"),
]
projects=[
    ("Algerian Prayer Times API", "Node.js, Express, REST", "API REST par wilaya avec calendriers, export CSV et spécification OpenAPI.", "https://algerian-prayer-times-api-lina-a760.vercel.app"),
    ("World Countries API", "Node.js, Vercel Functions, JSON, SSR", "Répertoire de 249 entrées (pays et territoires, ISO 3166-1), recherche et rendu côté serveur.", "https://world-countries-ssr-api-lina-a760.vercel.app"),
    ("CV Editor", "HTML, CSS, JavaScript, jsPDF", "Éditeur multilingue avec aperçu en temps réel, personnalisation et export PDF.", "https://cv-editor-lina-a760.vercel.app"),
    ("Catalogues Excellence Tapis / Golden Carpet", "JavaScript, PWA", "Catalogues responsifs, interface arabe RTL, service worker et consultation hors ligne.", "https://catalogue-excellence-tapis-lina-a760.vercel.app"),
    ("Rare Finds Store / FAN SAN Industrie", "React, Vite, Django", "Démonstrations web de commerce et de catalogue industriel ; sites clients distincts.", "https://rare-finds-store-lina-a760.vercel.app"),
]
portfolio="https://lina-tireche.tech/portfolio"
allprojects=json.loads((ROOT/'projects.json').read_text())
def e(s):return escape(s,quote=True)
def anchor(label, url):return f'<a href="{e(url)}">{e(label)}</a>'
def pdf_link(label,url):return f'<link href="{e(url)}" color="#151515">{e(label)}</link>'
for n,f in [('Sans','LiberationSans-Regular.ttf'),('SansBold','LiberationSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/liberation/'+f))
pdfmetrics.registerFontFamily('Sans',normal='Sans',bold='SansBold')
base=dict(fontName='Sans',fontSize=11,leading=15.5,textColor=HexColor('#151515'),spaceAfter=4)
styles={
 'name':ParagraphStyle('name',**{**base,'fontName':'SansBold','fontSize':27,'leading':30,'spaceAfter':4}),
 'title':ParagraphStyle('title',**{**base,'fontName':'SansBold','fontSize':12,'leading':15,'spaceAfter':9}),
 'contact':ParagraphStyle('contact',**{**base,'fontSize':9.8,'leading':13,'spaceAfter':3}),
 'head':ParagraphStyle('head',**{**base,'fontName':'SansBold','fontSize':13,'leading':16,'spaceBefore':12,'spaceAfter':6,'keepWithNext':True}),
 'body':ParagraphStyle('body',**base),
 'project':ParagraphStyle('project',**{**base,'spaceAfter':7}),
}
story=[]
def p(s,k='body'):story.append(Paragraph(s,styles[k]))
p(name,'name');p(e(title),'title')
p(' | '.join(pdf_link(a,b) for a,b in contacts[:2]),'contact')
p(' | '.join(pdf_link(a,b) for a,b in contacts[2:]),'contact')
p('Profil professionnel','head');p(e(profile))
p('Compétences techniques','head')
for k,v in skills:p(f'<b>{e(k)} :</b> {e(v)}')
p('Formation','head')
for k,v in education:p(f'<b>{e(k)}</b> - {e(v)}')
p('Projets techniques','head')
for k,stack,desc,url in projects:
    p(f'<b>{pdf_link(k,url)}</b> - {e(stack)}<br/>{e(desc)}','project')
p('Autres réalisations : '+pdf_link('lina-tireche.tech/portfolio',portfolio),'contact')
doc=SimpleDocTemplate(str(ROOT/'CV_Lina_Tireche.pdf'),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=34,bottomMargin=30,title='Lina Tireche - Ingénieure réseaux, Full-stack et DevOps',author=name)
doc.build(story)

# Editable DOCX with normal paragraphs and genuine heading styles.
d=Document()
sec=d.sections[0];sec.top_margin=Mm(11);sec.bottom_margin=Mm(11);sec.left_margin=Mm(15);sec.right_margin=Mm(15)
sec.page_width=Mm(210);sec.page_height=Mm(297)
normal=d.styles['Normal'];normal.font.name='Arial';normal.font.size=Pt(10);normal.font.color.rgb=RGBColor(21,21,21)
normal.paragraph_format.space_after=Pt(3);normal.paragraph_format.line_spacing=1.08
h=d.styles['Heading 1'];h.font.name='Arial';h.font.size=Pt(13);h.font.bold=True;h.font.color.rgb=RGBColor(21,21,21);h.paragraph_format.space_before=Pt(7);h.paragraph_format.space_after=Pt(3)
def link(paragraph,text,url):
    rel=paragraph.part.relate_to(url,RT.HYPERLINK,is_external=True)
    node=OxmlElement('w:hyperlink');node.set(qn('r:id'),rel)
    r=OxmlElement('w:r');props=OxmlElement('w:rPr');color=OxmlElement('w:color');color.set(qn('w:val'),'151515');props.append(color);r.append(props)
    t=OxmlElement('w:t');t.text=text;r.append(t);node.append(r);paragraph._p.append(node)
p0=d.add_paragraph();r=p0.add_run(name);r.bold=True;r.font.size=Pt(26)
p0=d.add_paragraph();p0.add_run(title).bold=True
for group in (contacts[:2],contacts[2:]):
    p0=d.add_paragraph()
    for i,(a,b) in enumerate(group):
        if i:p0.add_run(' | ')
        link(p0,a,b)
d.add_heading('Profil professionnel',1);d.add_paragraph(profile)
d.add_heading('Compétences techniques',1)
for k,v in skills:
    p0=d.add_paragraph();p0.add_run(k+' : ').bold=True;p0.add_run(v)
d.add_heading('Formation',1)
for k,v in education:
    p0=d.add_paragraph();p0.add_run(k+' - ').bold=True;p0.add_run(v)
d.add_heading('Projets techniques',1)
for k,stack,desc,url in projects:
    p0=d.add_paragraph();p0.add_run(k).bold=True;p0.add_run(' - '+stack);p0.add_run().add_break();p0.add_run(desc)
p0=d.add_paragraph('Autres réalisations : ');link(p0,'lina-tireche.tech/portfolio',portfolio)
d.core_properties.title='CV - Lina Tireche';d.core_properties.author=name
d.save(ROOT/'CV_Lina_Tireche.docx')

# Semantic web CV plus full existing project directory.
html=f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="CV de Lina Tireche, ingénieure réseaux, développement full-stack et DevOps."><meta name="theme-color" content="#d4ff3f"><title>CV - Lina Tireche</title><link rel="stylesheet" href="/style.css"><link rel="icon" href="/favicon.svg"></head>
<body><a class="skip" href="#cv">Aller au CV</a><header class="nav"><a class="brand" href="https://lina-tireche.tech">LT<span>.</span></a><nav aria-label="Navigation"><a href="https://lina-tireche.tech">Portfolio</a><a class="button" href="/CV_Lina_Tireche.pdf" download>PDF ↓</a><button id="print-cv" class="button secondary" type="button">Imprimer</button></nav></header>
<main id="cv" class="shell"><article class="resume"><header class="identity"><h1>{name}</h1><p class="role">{e(title)}</p><address>{' · '.join(anchor(a,b) for a,b in contacts)}</address></header>
<section><h2>Profil professionnel</h2><p>{e(profile)}</p></section>
<section><h2>Compétences techniques</h2><ul class="skills">{''.join(f'<li><strong>{e(k)} :</strong> {e(v)}</li>' for k,v in skills)}</ul></section>
<section><h2>Formation</h2>{''.join(f'<div class="entry"><h3>{e(k)}</h3><p>{e(v)}</p></div>' for k,v in education)}</section>
<section><h2>Projets techniques</h2>{''.join(f'<div class="entry"><h3>{anchor(k,url)}</h3><p class="tech">{e(stack)}</p><p>{e(desc)}</p></div>' for k,stack,desc,url in projects)}<a href="{portfolio}">Voir le portfolio complet</a></section></article>
<section class="directory"><h2>Répertoire des projets</h2><p>Les démonstrations et les sites clients restent distincts.</p><div class="filters"><label>Rechercher un projet <input id="project-search" type="search" placeholder="API, PWA, calculatrice…"></label><label><input id="with-code" type="checkbox"> Dépôt GitHub disponible</label><label><input id="with-client" type="checkbox"> Site client</label><button id="reset-filter" type="button">Effacer les filtres</button></div><p id="project-count" role="status"></p><div class="grid">{''.join(f'<article><h3>{anchor(v["title"],v["url"])}</h3><p>{e(v["summary"])}</p><div class="links">{anchor("Démo",v["url"])}'+(anchor("Code GitHub",v["repo"]) if v.get("repo") else "")+(anchor("Site client",v["client"]) if v.get("client") else "")+'</div></article>' for v in allprojects)}</div></section></main><footer><a href="https://lina-tireche.tech">Portfolio</a> · <a href="mailto:contact@lina-tireche.tech">Contact</a></footer><script src="/app.js" defer></script></body></html>'''
(ROOT/'index.html').write_text(html,encoding='utf-8')
