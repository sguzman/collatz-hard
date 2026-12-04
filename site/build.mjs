import {readFileSync,writeFileSync,mkdirSync,cpSync,rmSync,statSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve,dirname} from 'node:path';
const root=resolve(import.meta.dirname,'..'), source=resolve(root,'hardware/rev-a/refined-release'), out=resolve(root,'build/site');
const manifest=readFileSync(resolve(source,'SHA256SUMS'),'utf8');
const files=manifest.trim().split('\n').map(line=>{const m=line.match(/^([a-f0-9]{64})  \.\/(.+)$/);if(!m||m[2].split('/').includes('..'))throw Error('Bad manifest entry');const file=m[2];const actual=createHash('sha256').update(readFileSync(resolve(source,file))).digest('hex');if(actual!==m[1])throw Error('Hash mismatch '+file);return file;});
if(files.length!==29||new Set(files).size!==29)throw Error('Unexpected release file count');
rmSync(out,{recursive:true,force:true});mkdirSync(out,{recursive:true});
for(const f of ['index.html','style.css','logic.mjs','demo.mjs','viewer.mjs'])cpSync(resolve(root,'site',f),resolve(out,f));
for(const f of [...files,'SHA256SUMS']){const target=resolve(out,'assets',f);mkdirSync(dirname(target),{recursive:true});cpSync(resolve(source,f),target);}
const html=readFileSync(resolve(out,'index.html'),'utf8');
for(const m of html.matchAll(/(?:href|src|data)="([^"]+)"/g)){const f=m[1];if(f.startsWith('#')||f.startsWith('https://')||f==='./')continue;if(!statSync(resolve(out,f)).isFile())throw Error('Missing '+f);}
console.log('PASS: 29 immutable asset hashes, 30 copied release files, local HTML references');
