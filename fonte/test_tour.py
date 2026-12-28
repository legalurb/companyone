# Confere o vídeo de apresentação: não toca sozinho, toca com som, pula de parte, pausa fora da tela e volta ao começo no fim.
import subprocess, time, json
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','/tmp/site/serve.py','/tmp/site/dist/site','8766'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(0.8)
ST='''()=>{const v=document.querySelector('.js-tour');return {paused:v.paused,muted:v.muted,t:+v.currentTime.toFixed(1),src:v.currentSrc.split('/').pop(),dur:v.duration,on:[...document.querySelectorAll('.tour__seg')].findIndex(b=>b.classList.contains('is-on'))+1,bt:document.querySelector('.js-tour-play-t').textContent,big:!document.querySelector('.js-tour-big').hidden,sw:document.documentElement.scrollWidth-document.documentElement.clientWidth}}'''
def ok(c,m): print('ok  ' if c else 'FALHOU',m); assert c,m
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-gpu'])
        for W,H,dpr,tag in [(1440,900,2,'pc'),(390,844,3,'cel')]:
            c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=dpr,is_mobile=tag=='cel',has_touch=tag=='cel'); g=c.new_page(); er=[]
            g.on('console',lambda m: er.append(m.text) if m.type=='error' else None); g.on('pageerror',lambda e: er.append(str(e)))
            S=lambda: g.evaluate(ST)
            g.goto('http://127.0.0.1:8766/index.html'); g.evaluate("document.querySelector('.tour__frame').scrollIntoView({block:'center'})"); g.wait_for_timeout(1500)
            s=S(); ok(s['paused'] and s['big'] and s['bt']=='Tocar' and s['sw']<=0,tag+' parado, com o botão de assistir'); g.screenshot(path=f'/tmp/site/shots/filme_{tag}_1.png')
            g.click('.js-tour-big'); g.wait_for_timeout(2500); s=S(); print(s); ok(not s['paused'] and not s['muted'] and s['t']>1 and not s['big'],tag+' toca com som')
            g.click('.tour__li:nth-child(6) .tour__seg'); g.wait_for_timeout(4500); s=S(); ok(s['on']==6 and s['t']>63,tag+' pula para a parte 6'); g.screenshot(path=f'/tmp/site/shots/filme_{tag}_2.png')
            g.evaluate("window.scrollTo(0,document.body.scrollHeight)"); g.wait_for_timeout(1200); ok(S()['paused'],tag+' pausa fora da tela')
            g.evaluate("document.querySelector('.tour__frame').scrollIntoView({block:'center'})"); g.wait_for_timeout(800); ok(S()['paused'],tag+' não volta a tocar sozinho')
            g.click('.js-tour-play'); g.wait_for_timeout(500); g.evaluate("document.querySelector('.js-tour').currentTime=123.6"); g.wait_for_timeout(2800); s=S(); ok(s['paused'] and s['big'] and s['t']==0,tag+' volta ao começo no fim')
            ok(not er,tag+' sem erro no console '+str(er[:3])); c.close()
        b.close()
finally: srv.terminate()
