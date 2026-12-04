import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
const source = JSON.parse(readFileSync(new URL('../hardware/rev-a/netlist.json', import.meta.url)));
const xml = readFileSync(process.argv[2], 'utf8');
const decode = s => s.replace(/&quot;/g,'"').replace(/&apos;/g,"'").replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&');
const attrs = s => Object.fromEntries([...s.matchAll(/([\w-]+)="([^"]*)"/g)].map(m=>[m[1],decode(m[2])]));
const expected = new Map(), actual = new Map();
for (const p of source.parts) p.pins.forEach((net,i)=>expected.set(p.ref+':'+(i+1),net));
const section=xml.match(/<nets>([\s\S]*?)<\/nets>/);
assert(section,'missing nets section');
for(const match of section[1].matchAll(/<net\s+([^>]+)>([\s\S]*?)<\/net>/g)){
  const net=attrs(match[1]).name;
  assert(net,'missing net name');
  for(const node of match[2].matchAll(/<node\s+([^>]+)\/?\s*>/g)){
    const a=attrs(node[1]);
    if(a.ref.startsWith('#'))continue;
    const key=a.ref+':'+a.pin;
    assert(expected.has(key),'unexpected pin '+key);
    assert(!actual.has(key),'duplicate pin '+key);
    actual.set(key,net);
  }
}
for(const [key,net] of expected){
  const got=actual.get(key);
  if(net===null){assert(got===undefined||got.startsWith('unconnected-'),'unexpected connection '+key+': '+got);continue;}
  assert(got===net||got==='/'+net,'pin '+key+' expected '+net+' got '+got);
}
console.log('PASS: exported KiCad netlist agrees with canonical pin map ('+expected.size+' physical pins)');
