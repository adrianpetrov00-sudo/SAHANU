"""Optional Playwright browser checks. Run with installed Chromium, or playwright install chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil, json, os
root=Path(__file__).resolve().parent
errors=[]
with sync_playwright() as pw:
    chromium=os.environ.get('CHROMIUM')
    browser=pw.chromium.launch(headless=True,**({'executable_path':chromium} if chromium else {}))
    page=browser.new_page(viewport={'width':1100,'height':900});page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content((root/'SAHANU-Open-Atlas.html').read_text());page.click('#door');page.wait_for_timeout(500)
    assert page.evaluate('formula')=='z^5-1'
    page.click('#atlas');page.wait_for_timeout(400);assert page.evaluate('atlasTiles.length')==9
    page.click('#atlas');page.click('#map');page.wait_for_timeout(300)
    data=page.evaluate('Array.from(grid.buf).map(v=>Number.isNaN(v)?null:v)');page.click('#mesh');page.wait_for_timeout(300)
    assert data==page.evaluate('Array.from(grid.buf).map(v=>Number.isNaN(v)?null:v)')
    page.click('#fit');page.click('[data-tr="1,0,0"]');assert page.evaluate('region[0].toString()')=='1';page.click('[data-tr="-1,0,0"]');assert page.evaluate('formula')=='z^5-1'
    page.click('#layer');assert page.evaluate('formula')=='x';page.click('#map');page.wait_for_timeout(200)
    assert not errors,errors
    browser.close()
print(json.dumps({'browserErrors':errors,'passed':True,'testMode':'Chromium set_content'},indent=2))
