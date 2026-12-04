"""CI-only browser smoke; no browser-side dependencies."""
from pathlib import Path
import subprocess, time, urllib.request
from playwright.sync_api import sync_playwright
out=Path("build/site").resolve()
server=subprocess.Popen(["python3","-m","http.server","8765","--bind","127.0.0.1","--directory",str(out)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            urllib.request.urlopen("http://127.0.0.1:8765/",timeout=1).close()
            break
        except OSError:
            time.sleep(.1)
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True,args=['--enable-unsafe-swiftshader'])
        page=browser.new_page(viewport={"width":1280,"height":900})
        errors=[]
        external=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.on("request",lambda req: external.append(req.url) if not req.url.startswith(("http://127.0.0.1:8765/","data:","blob:")) else None)
        page.goto("http://127.0.0.1:8765/")
        page.locator("#mesh-status").get_by_text("Actual STEP geometry",exact=False).wait_for(timeout=30000)
        page.locator("#mesh-view").wait_for(state="visible")
        for n in range(16):
            for i in range(4):
                bit=page.locator(f'button[data-bit="{i}"]')
                if (bit.get_attribute("aria-pressed")=="true") != bool(n&(1<<i)):
                    bit.focus()
                    page.keyboard.press("Space")
            y=3*n+1 if n%2 else n//2
            assert page.locator("#result").inner_text().startswith(f"{n} → {y}")
            for i in range(6):
                assert page.locator(f'[data-led="{i}"] .state').inner_text()==str((y>>i)&1)
        canvas=page.locator("#mesh-view")
        before=canvas.evaluate("(c)=>c.toDataURL()")
        page.locator('[data-orbit="right"]').click()
        page.wait_for_function("(before)=>document.querySelector('#mesh-view').toDataURL()!==before",arg=before)
        page.locator('[data-orbit="reset"]').click()
        page.wait_for_function("(before)=>document.querySelector('#mesh-view').toDataURL()===before",arg=before)
        assert canvas.evaluate("""(c)=>{const gl=c.getContext('webgl2'),p=new Uint8Array(c.width*c.height*4);gl.readPixels(0,0,c.width,c.height,gl.RGBA,gl.UNSIGNED_BYTE,p);const colors=new Set();for(let i=0;i<p.length;i+=16)colors.add(p.slice(i,i+3).join(','));return colors.size>20;}""")
        canvas.screenshot(path="build/site-model.png")
        page.screenshot(path="build/site-desktop.png",full_page=True)
        page.set_viewport_size({"width":390,"height":844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.screenshot(path="build/site-mobile.png",full_page=True)
        assert not errors,errors
        assert not external,external
        browser.close()
        print("PASS: keyboard toggles all 16 states, LED states, genuine canvas orbit/reset, mobile width, no page errors or external requests")
finally:
    server.terminate()
    server.wait()
