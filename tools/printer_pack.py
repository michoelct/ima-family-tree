"""Builds the printer pack: every newspaper print item as a ready-to-send PDF at its exact size, an instruction sheet
for the printing company, and one zip with everything.

Run:  python tools/printer_pack.py            (writes to Downloads/"Ima Journal - printer pack")
      python tools/printer_pack.py --no-newspaper   (without the newspaper centrefold / side-by-side trees)
      python tools/printer_pack.py OUTDIR

Needs Google Chrome and pymupdf (pip install pymupdf). It serves the app from this folder on a free local port,
renders each job through tools/print-job.html in headless Chrome, checks the page count and size of every file,
and writes the instructions from what it actually produced. Re-run it whenever the sheet changes.
"""
import html
import http.server
import os
import shutil
import socket
import subprocess
import sys
import threading
import time
import zipfile
from functools import partial

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NO_NEWSPAPER = '--no-newspaper' in sys.argv   # leave out the newspaper centrefold and side-by-side trees
sys.argv = [a for a in sys.argv if a != '--no-newspaper']
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.expanduser('~'), 'Downloads', 'Ima Journal - printer pack')
CHROME = next((p for p in [r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                           r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
                           '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', 'google-chrome'] if shutil.which(p) or os.path.exists(p)), None)

# (file name, job, paper, what it is, how to print it)
JOBS = [
    ('01 Name badges - for the printer (57x87 mm, 3 mm bleed).pdf', 'badges-shop', None, 'Name badges, one per page',
     'Choose ONE of 01, 01b or 01c. Finished size 57 x 87 mm (upright). Each page is 63 x 93 mm = the card plus 3 mm bleed on every side: trim every page to 57 x 87 mm, centred. '
     'Print full colour, one side, on 300-350 gsm silk or matt card. One of each page.'),
    ('01b Name badges - OPTION branch diamond, red card (57x87 mm, 3 mm bleed).pdf', 'badges-shop&branch=mark', None,
     'OPTION - the same badges with a small diamond in the family-tree colours beside the QR code',
     'Choose ONE of 01, 01b or 01c. Printing exactly as 01: page 63 x 93 mm, trim every page to 57 x 87 mm, 300-350 gsm card.'),
    ('01c Name badges - OPTION branch diamond, card in the branch colour (57x87 mm, 3 mm bleed).pdf', 'badges-shop&branch=card', None,
     "OPTION - as 01b, but each card's frame is printed in its family branch colour (green, orange, blue or plum)",
     "Choose ONE of 01, 01b or 01c. Printing exactly as 01; the bleed on each page is in that card's own frame colour."),
    ('02 Name badges - A4 sheets to cut at home.pdf', 'badges-a4', None, 'The same badges, several to an A4 sheet',
     'Only if printing at home or on an office printer: A4 portrait, print at 100 % (actual size), cut on the grey dashed lines. Not needed by the printing company.'),
    ('03 Table sign - one big QR code (A4).pdf', 'sign', None, 'Table sign with one large QR code',
     'A4 portrait, full colour, print at 100 %. Card or 170 gsm paper; fits an A4 table stand.'),
    ('04 Family table signs - one per family name (A4).pdf', 'signs-family', None, 'One sign for each family name (The Fass Family Journal, ...)',
     'A4 portrait, one page per family, full colour, print at 100 %.'),
]
for n, (job, title) in enumerate([('sun', 'Poster - the Sun (the whole family in one circle)'),
                                  ('chart', 'Poster - Generations (one row per generation)'),
                                  ('centre', 'Newspaper centrefold - the whole tree across two facing pages'),
                                  ('side', 'Newspaper side by side - the family split over two facing pages')][:2 if NO_NEWSPAPER else 4]):
    for paper in ('A3', 'A2', 'A1'):
        JOBS.append((f'{5 + n:02d} {title.split(" - ")[0]} - {title.split(" - ")[1].split(" (")[0]} ({paper}).pdf'.replace('/', '-'), job, paper, title,
                     f'{paper} (portrait or landscape - see Page size), full colour, print at 100 % (actual size, no "fit to page"). Satin or matt poster paper, 170-200 gsm, or foam board for display. '
                     'The thin cream border is part of the design - no trimming needed. Order the one paper size you want; the three files are the same design.'))


def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p


def render(port, job, paper, dest):
    url = f'http://127.0.0.1:{port}/tools/print-job.html?job={job}&v={int(time.time())}' + (f'&paper={paper}' if paper else '')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--virtual-time-budget=60000', '--run-all-compositor-stages-before-draw',
                    '--no-pdf-header-footer', f'--print-to-pdf={dest}', url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)


def describe(path):
    d = pymupdf.open(path)
    r = d[0].rect
    mm = lambda pt: round(pt / 72 * 25.4)
    return len(d), f'{mm(r.width)} x {mm(r.height)} mm'


def main():
    if not CHROME:
        sys.exit('Google Chrome was not found.')
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.lower().endswith(('.pdf', '.zip')):
            os.remove(os.path.join(OUT, f))
    port = free_port()
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), partial(http.server.SimpleHTTPRequestHandler, directory=ROOT))
    srv.RequestHandlerClass.log_message = lambda *a: None
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    made = []
    for name, job, paper, what, how in JOBS:
        dest = os.path.join(OUT, name)
        print('rendering', name, flush=True)
        render(port, job, paper, dest)
        if not os.path.exists(dest) or os.path.getsize(dest) < 2000:
            print('  FAILED', name); continue
        pages, size = describe(dest)
        made.append((name, what, how, pages, size))
        print(f'  {pages} page(s), {size}')
    # the instruction sheet
    rows = ''.join(f'<tr><td><b>{html.escape(n)}</b><br><span>{html.escape(w)}</span></td><td>{p}</td><td>{s}</td><td>{html.escape(h)}</td></tr>' for n, w, h, p, s in made)
    sheet = f'''<!doctype html><meta charset="utf-8"><style>
      @page {{ size: A4 landscape; margin: 12mm; }} body {{ font-family: Arial, sans-serif; font-size: 9.5pt; color: #222; }}
      h1 {{ color: #b3121f; font-size: 18pt; margin: 0 0 2mm; }} p {{ margin: 1mm 0 3mm; }}
      table {{ border-collapse: collapse; width: 100%; }} th, td {{ border: 0.3mm solid #bbb; padding: 1.6mm 2mm; vertical-align: top; text-align: left; }}
      th {{ background: #b3121f; color: #fff; }} td span {{ color: #666; }} tr {{ break-inside: avoid; }}</style>
      <h1>The Ima Family Journal - print instructions</h1>
      <p>Event: Sunday 6 December 2026. All files are print-ready PDFs at their real size - please print at 100 % (actual size), full colour, and do not scale to fit.
      Fonts and images are embedded. The name badges carry QR codes: please do not crop into the badge area beyond the 57 x 87 mm trim.</p>
      <table><tr><th>File</th><th>Pages</th><th>Page size</th><th>How to print</th></tr>{rows}</table>
      <p style="margin-top:4mm">Made {time.strftime('%d %B %Y %H:%M')} from the live family list. Questions: contact the person who sent you these files.</p>'''
    tmp = os.path.join(OUT, '_sheet.html')
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(sheet)
    shutil.copy(tmp, os.path.join(ROOT, 'tools', '_sheet.html'))
    render_sheet = os.path.join(OUT, '00 Instructions for the printer.pdf')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={render_sheet}',
                    f'http://127.0.0.1:{port}/tools/_sheet.html'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    os.remove(tmp); os.remove(os.path.join(ROOT, 'tools', '_sheet.html'))
    srv.shutdown()
    z = os.path.join(OUT, 'Ima Journal - printer pack.zip')
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(os.listdir(OUT)):
            if f.endswith('.pdf'):
                zf.write(os.path.join(OUT, f), f)
    print('done:', OUT, f'({len(made)} of {len(JOBS)} files)')


if __name__ == '__main__':
    main()
