import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {evaluate,bits} from './logic.mjs';
const rows=readFileSync(new URL('../verification/truth-table.csv',import.meta.url),'utf8').trim().split('\n').slice(1);
assert.equal(rows.length,16);
for(const [i,row] of rows.entries()){const [n,ib,v,y,ob]=row.split(',');assert.equal(+n,i);const s=evaluate(+n);assert.equal(s.y,+y);assert.equal(+s.valid,+v);assert.equal(bits(s.n,4),ib);assert.equal(bits(s.y,6),ob);assert.equal(s.odd,3*i+1);assert.equal(s.even,i>>1);}
for(const n of [-1,16,1.5,NaN])assert.throws(()=>evaluate(n),RangeError);
console.log('PASS: all 16 states match frozen truth table; intermediate arithmetic and bounds');
