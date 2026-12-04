import {evaluate,bits} from './logic.mjs';
let n=7;
const root=document.querySelector('#demo'),inputs=root.querySelectorAll('button[data-bit]'),outputs=root.querySelectorAll('[data-led]');
function update(){
 const s=evaluate(n);
 for(const b of inputs){const on=Boolean(n&(1<<Number(b.dataset.bit)));b.setAttribute('aria-pressed',String(on));b.querySelector('.state').textContent=on?'1':'0';}
 for(const led of outputs){const on=Boolean(s.y&(1<<Number(led.dataset.led)));led.classList.toggle('on',on);led.querySelector('.state').textContent=on?'1':'0';}
 root.querySelector('#result').textContent=n===0?'0 → 0 (invalid sentinel)':n+' → '+s.y;
 root.querySelector('#signals').textContent='Input '+bits(n,4)+' · U1 sum '+bits(s.low,4)+' · carry '+s.carry+' · U2 sum '+bits(s.high,4)+' · mux selects '+(s.select?'3n+1':'n/2')+' · output '+bits(s.y,6);
}
for(const b of inputs)b.addEventListener('click',()=>{n^=1<<Number(b.dataset.bit);update();});
update();
