import {readFileSync} from "node:fs";
function verify(data){
  const pins=Object.fromEntries(data.parts.map(p=>[p.ref,p.pins]));
  const assert=(c,m)=>{if(!c)throw new Error(m)};
  const refs=new Set();
  for(const p of data.parts){assert(!refs.has(p.ref),"duplicate ref");refs.add(p.ref);}
  for(let n=0;n<16;n++){
    const nets={GND:0,VCC:1};
    for(let i=0;i<4;i++)nets["N"+i]=(n>>i)&1;
    const read=(r,p)=>{const key=pins[r][p-1];assert(key!==null && Object.hasOwn(nets,key),`undefined input ${r}.${p} ${key}`);return nets[key]};
    const write=(r,p,v)=>{const key=pins[r][p-1];if(key!==null){assert(!Object.hasOwn(nets,key),`multiple drivers ${key}`);nets[key]=v;}};
    for(const r of ["U1","U2"]){
      assert(read(r,16)===1&&read(r,8)===0,"bad power "+r);
      const a=[5,3,14,12].reduce((v,p,i)=>v+(read(r,p)<<i),0);
      const b=[6,2,15,11].reduce((v,p,i)=>v+(read(r,p)<<i),0);
      const s=a+b+read(r,7);
      [4,1,13,10,9].forEach((p,i)=>write(r,p,(s>>i)&1));
    }
    for(const r of ["U3","U4"]){
      assert(read(r,16)===1&&read(r,8)===0,"bad power "+r);
      const sel=read(r,1), en=read(r,15);
      for(const [a,b,y] of [[2,3,4],[5,6,7],[11,10,9],[14,13,12]]){
        const av=read(r,a),bv=read(r,b);write(r,y,en?0:sel?bv:av);
      }
    }
    const y=Array.from({length:6},(_,i)=>nets["Y"+i]<<i).reduce((a,b)=>a+b,0);
    assert(y===(n%2?3*n+1:n/2),`n=${n}: wrong result ${y}`);
    for(let i=0;i<4;i++){assert(pins["SW"+(i+1)].join()==="VCC,N"+i,"switch");assert(pins["R"+(i+1)].join()==="N"+i+",GND","pulldown");assert(pins["C"+(i+1)].join()==="VCC,GND","bypass");}
    for(let i=0;i<6;i++){assert(pins["R"+(i+5)].join()===`Y${i},LED${i}`,"LED resistor");assert(pins["D"+(i+1)].join()===`GND,LED${i}`,"LED polarity");}
    assert(pins.J1.join()==="VCC,GND","power header");assert(pins.J2.join()==="GND,Y0,Y1,Y2,Y3,Y4,Y5","output header");
  }
  return "PASS: 16/16 pin-level states, support connection checks; ideal digital model only.";
}
console.log(verify(JSON.parse(readFileSync(new URL("../hardware/rev-a/netlist.json",import.meta.url),"utf8"))));
