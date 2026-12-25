"""Typeset the reader's guide with one lesson per page."""
import base64
import os
import re
from pathlib import Path

from markdown import markdown
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
parts = (root / 'docs/start-here.md').read_text(encoding='utf8').split('\n## ')
parts[0] += '\n## 1. Three kinds of return\n' + parts.pop(1).split('\n', 1)[1]
parts.extend(['How to check the evidence\n' + """
The companion is a working paper and a collection of experiments. Scott A. Sundy’s project used AI assistance for writing, code and analysis. The results have internal checks. They still need outside replication.

### Try it without programming

Open Explore-Recurrence.html in a browser. Choose case C and keep 87 changes without extra information. Two next numbers are possible. Keep one more reading. Can you now predict the next number? How many full states still fit?

### Follow the evidence in the repository

- **docs/projects.md** connects the three projects and links to the original results.
- **docs/findings.md** traces each numerical claim to a table or experiment.
- **docs/recurrence-evidence.md** compares the research with the literature.
- **theory.md** gives the proof for the two neighboring dials.
- **RELEASE.md** lists which calculations were rerun and which were archived.

### Two starting points in the literature

J. P. Crutchfield, “Unreconstructible at any radius,” Physics Letters A 171, 52–60 (1992). How do measurements affect what we can reconstruct?

J. P. Crutchfield and K. Kaneko, “Are Attractors Relevant to Turbulence?” Physical Review Letters 60, 2715–2718 (1988). What if a system takes an extraordinarily long time to settle?

These papers motivate questions. The authors did not validate the calculations in this guide.
"""])
style = """<style>
@page{size:letter;margin:0}
*{box-sizing:border-box}body{margin:0;color:#193644;font:12.3pt/1.47 'DejaVu Sans',sans-serif}
article{width:8.5in;height:11in;position:relative;padding:0.62in 0.73in;break-after:page}
article:last-child{break-after:auto}h1,h2{font:normal 2em/1.14 'DejaVu Serif',serif;margin:21pt 0 14pt}
h1{font-size:2.24em}h3{font-size:1.1em;color:#12665e}p{margin:0 0 12pt}
table{border-collapse:collapse;font-size:.87em;width:100%;margin:0 0 16pt}
td,th{padding:6pt;text-align:left;border-bottom:1px solid #d1ddda}
th{background:#dcedea}tr:nth-child(even){background:#f1f5f5}
img{width:100%}strong{color:#0e625b}li{margin:5pt 0}
header,footer{font:bold 9pt 'DejaVu Sans',sans-serif;color:#106659;letter-spacing:.07em}
header{border-bottom:1.6pt solid #12665e;padding-bottom:12pt}
footer{position:absolute;bottom:.45in;left:.73in;right:.73in;padding-top:10pt;border-top:1px solid #97b9b6}
span{float:right}aside{background:#f7f2e9;border-left:3pt solid #bb572c;padding:11pt;font-size:.91em}
</style>"""
prompts = [
    "If you only saw a photograph, which details needed to predict the future might be missing?",
    "", "If the tap dripped once and then froze, what else could you use to keep time?",
    "", "What changes if a detector can see the direction of travel as well as the number of particles?",
    "", "Which question would you choose if you only wanted to know how long the pattern lasts?",
    "Could a system be on a cycle long before anyone watching it realizes that?",
    "", "", "", ""]
image = base64.b64encode((root / 'event-cycles.png').read_bytes()).decode()
html = '<meta charset="utf-8"><title>Did everything repeat? A guide to recurrence</title>' + style
for i, part in enumerate(parts):
    body = re.sub(r'^\[.*$', '', part, flags=re.M).strip()
    body = body.replace('[identical 87-number histories](../data/memory_witness.csv)', 'identical 87-number histories')
    body = markdown(('## ' if i else '') + body, extensions=['tables'])
    body = body.replace('../event-cycles.png', 'data:image/png;base64,' + image)
    prompt = f'<aside><strong>Think it through</strong><br>{prompts[i]}</aside>' if prompts[i] else ''
    html += f"""<article><header>RECURRENCE AND OBSERVABILITY <span>READER’S GUIDE</span></header>
    <div>{body}{prompt}</div><footer>SCOTT A. SUNDY &nbsp; / &nbsp; WORKING DRAFT 1.1.0
    <span>{i+1:02d} &nbsp; / &nbsp; {len(parts)}</span></footer></article>"""
with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    page = browser.new_page()
    page.set_content(html)
    page.emulate_media(media='print')
    page.evaluate("""() => { for (const a of document.querySelectorAll('article')){
      const bottom = el=>a.querySelector(el).getBoundingClientRect().bottom;
      let size=12.3;
      while(bottom('div')>a.querySelector('footer').getBoundingClientRect().top-18){
       size-=.15; if(size<9)throw Error('Content overflow');a.style.fontSize=size+'pt';
      }
    }}""")
    page.pdf(path=str(root/'A-Guide-to-Recurrence.pdf'),prefer_css_page_size=True,print_background=True)
    browser.close()
