"""Local Playwright smoke and interaction tests; run against the static demo."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
BASE=os.environ.get('CREDITSCOPE_URL','http://127.0.0.1:8765/')
OUT=Path(os.environ.get('CREDITSCOPE_QA','/tmp/creditscope-qa')); OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}),args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':980},device_scale_factor=1)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(BASE)
    page.get_by_role('heading',name='Risk, seen with clarity.').wait_for()
    page.evaluate('document.fonts.ready')
    page.screenshot(path=str(OUT/'landing.png'),full_page=False)
    page.get_by_role('link',name='Explore CreditScope').click()
    page.get_by_role('heading',name='Portfolio overview').wait_for()
    assert page.get_by_text('1,250',exact=True).count()>=1
    page.screenshot(path=str(OUT/'overview.png'),full_page=False)
    page.get_by_role('link',name='Case explorer').click()
    page.get_by_role('heading',name='Case explorer').wait_for()
    page.locator('#band').select_option('Higher')
    page.get_by_role('button',name='Open →').first.click()
    page.get_by_role('heading',name='Scenario studio').wait_for()
    before=page.locator('.score-plate .score').inner_text()
    page.locator('input[name=credit_score]').fill('480')
    page.get_by_role('button',name='Recalculate estimate').click()
    after=page.locator('.score-plate .score').inner_text()
    assert before!=after,(before,after)
    page.get_by_role('button',name='Reset example').click()
    page.screenshot(path=str(OUT/'scenario.png'),full_page=False)
    page.get_by_role('link',name='Model evidence').click()
    page.get_by_role('heading',name='Model evidence').wait_for()
    page.locator('#model-select').select_option('Random forest')
    assert 'Random forest' in page.locator('.model-grid').first.inner_text()
    page.screenshot(path=str(OUT/'models.png'),full_page=False)
    page.get_by_role('link',name='Case explorer').click()
    page.locator('#band').select_option('All')
    page.locator('#search').fill('CS-')
    with page.expect_download() as d:
        page.get_by_role('button',name='Export filtered CSV').click()
    assert d.value.suggested_filename.endswith('.csv')
    page.get_by_role('link',name='Research report').click()
    assert page.get_by_role('heading',name='Credit risk experiment').is_visible()
    page.set_viewport_size({'width':390,'height':844})
    for route in ['','overview','portfolio','scenario','models','report']:
        page.goto(BASE+'#'+route)
        page.locator('.logo').wait_for()
        page.wait_for_timeout(180)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),route
    page.goto(BASE)
    page.screenshot(path=str(OUT/'mobile.png'),full_page=False)
    assert not errors, errors
    browser.close()
    print('All browser flows passed: landing, overview, filtered explorer, scenario mutation/reset, model switch, CSV download, report and six mobile routes.')
