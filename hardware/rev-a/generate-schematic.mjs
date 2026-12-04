import {readFileSync,writeFileSync} from "node:fs";
function generate(data){
 const fmt=n=>Number(n.toFixed(3)).toString(),q=s=>JSON.stringify(String(s));
 let seq=1;const uid=()=>`c011a720-0000-4000-8000-${(seq++).toString(16).padStart(12,"0")}`;
 const root=uid(),font="(font (size 1.27 1.27))",hide=`(effects ${font} hide)`;
 const dipAdder=["S1","B1","A1","S0","A0","B0","CIN","GND","COUT","S3","B3","A3","S2","A2","B2","VCC"];
 const dipMux=["SEL","1A","1B","1Y","2A","2B","2Y","GND","3Y","3B","3A","4Y","4B","4A","~{EN}","VCC"];
 const types={
  CD74HC283:{prefix:"U",names:dipAdder,out:[1,4,9,10,13],power:[8,16],dip:true},
  SN74HC157:{prefix:"U",names:dipMux,out:[4,7,9,12],power:[8,16],dip:true},
  Switch:{prefix:"SW",names:["1","2"]},
  Resistor:{prefix:"R",names:["1","2"]},
  Capacitor:{prefix:"C",names:["1","2"]},
  PolarCap:{prefix:"C",names:["+","-"]},
  LED:{prefix:"D",names:["K","A"]},
  PowerHeader:{prefix:"J",names:["5V","GND"],connector:true},
  OutputHeader:{prefix:"J",names:["GND","Y0","Y1","Y2","Y3","Y4","Y5"],connector:true},
  PowerFlag:{prefix:"#FLG",names:["PWR"],flag:true}
 };
 function classify(p){return p.ref[0]==="U"?p.part:p.ref.startsWith("SW")?"Switch":p.ref[0]==="R"?"Resistor":p.ref[0]==="D"?"LED":p.ref==="C5"?"PolarCap":p.ref[0]==="C"?"Capacitor":p.ref==="J1"?"PowerHeader":"OutputHeader"}
 function geom(t){
   return t.names.map((name,i)=>{
     const p=i+1,side=t.dip?(p<=8?-1:1):t.connector||t.flag?-1:p===1?-1:1;
     const y=t.dip?(10.16-2.54*(p<=8?i:16-p)):t.connector?(2.54*(Math.ceil(t.names.length/2)-1-i)):0;
     const x=side*(t.dip?15.24:t.connector?10.16:t.flag?5.08:10.16);
     const len=t.dip?5.08:t.connector?5.08:t.flag?5.08:5.08;
     const kind=t.flag?"power_out":t.power?.includes(p)?"power_in":t.out?.includes(p)?"output":t.dip?"input":"passive";
     return {p,name,side,x,y,len,kind,angle:side===-1?0:180};
   });
 }
 const stroke="(stroke (width 0.254) (type default))",fill="(fill (type none))";
 const line=(...pts)=>`(polyline (pts ${pts.map(([x,y])=>`(xy ${fmt(x)} ${fmt(y)})`).join(" ")}) ${stroke} ${fill})`;
 const rect=(x1,y1,x2,y2)=>`(rectangle (start ${x1} ${y1}) (end ${x2} ${y2}) ${stroke} (fill (type background)))`;
 function art(k,t){
   if(t.dip)return rect(-10.16,12.7,10.16,-10.16);
   if(t.connector)return rect(-5.08,2.54*Math.ceil(t.names.length/2),5.08,-2.54*Math.ceil(t.names.length/2));
   if(t.flag)return line([0,0],[0,2.54],[-1.27,1.27],[0,2.54],[1.27,1.27]);
   if(k==="Resistor")return rect(-5.08,1.27,5.08,-1.27);
   if(k==="Capacitor"||k==="PolarCap")return line([-5.08,0],[-1.27,0],[-1.27,3.81],[-1.27,-3.81])+" "+line([5.08,0],[1.27,0],[1.27,3.81],[1.27,-3.81])+(k==="PolarCap"?" "+line([-3.81,2.54],[-3.81,4.57])+" "+line([-4.825,3.555],[-2.795,3.555]):"");
   if(k==="Switch")return line([-5.08,0],[-2.54,0],[2.54,2.54])+" "+line([2.54,0],[5.08,0]);
   if(k==="LED")return line([-5.08,0],[-2.54,0],[-2.54,2.54],[-2.54,-2.54],[-2.54,0],[2.54,2.54],[2.54,-2.54],[-2.54,0])+" "+line([2.54,0],[5.08,0])+" "+line([0,3.81],[2.54,6.35],[1.27,6.35])+" "+line([2.54,6.35],[2.54,5.08]);
   throw Error(k);
 }
 function sym(k,t,embed){
   const id=embed?"CH:"+k:k, top=t.dip?15.24:t.connector?2.54*Math.ceil(t.names.length/2)+2.54:5.08;
   const prop=(n,v,x,y,e)=>`(property ${q(n)} ${q(v)} (at ${x} ${y} 0) ${e})`;
   const pins=geom(t).map(p=>`(pin ${p.kind} line (at ${fmt(p.x)} ${fmt(p.y)} ${p.angle}) (length ${fmt(p.len)}) (name ${q(p.name)} (effects (font (size 1.016 1.016)))) (number ${q(p.p)} (effects (font (size 1.016 1.016)))))`).join("\n");
   return `(symbol ${q(id)} (pin_names (offset 0.508)${!t.dip&&!t.connector?" hide":""}) (exclude_from_sim no) (in_bom ${t.flag?"no":"yes"}) (on_board ${t.flag?"no":"yes"}) ${prop("Reference",t.prefix,0,top,t.flag?hide:`(effects ${font})`)} ${prop("Value",k,0,top+2.54,`(effects ${font})`)} ${prop("Footprint","",0,0,hide)} ${prop("Datasheet","",0,0,hide)}
(symbol ${q(k+"_0_1")} ${art(k,t)})
(symbol ${q(k+"_1_1")} ${pins}))`;
 }
 const pos={U1:[50.8,55.88],U2:[147.32,55.88],U3:[243.84,55.88],U4:[340.36,55.88],J1:[30.48,116.84],J2:[370.84,162.56]};
 for(let i=0;i<4;i++){pos["SW"+(i+1)]=[81.28+i*81.28,116.84];pos["R"+(i+1)]=[81.28+i*81.28,144.78];pos["C"+(i+1)]=[81.28+i*81.28,175.26];}
 pos.C5=[30.48,175.26];
 for(let i=0;i<6;i++){pos["R"+(i+5)]=[35.56+i*60.96,215.9];pos["D"+(i+1)]=[35.56+i*60.96,246.38];}
 const all=[...data.parts.map(p=>({...p,k:classify(p)})),{ref:"#FLG01",part:"PWR_FLAG",k:"PowerFlag",footprint:"",pins:["VCC"]},{ref:"#FLG02",part:"PWR_FLAG",k:"PowerFlag",footprint:"",pins:["GND"]}];
 pos["#FLG01"]=[30.48,139.7];pos["#FLG02"]=[30.48,154.94];
 const elements=[];
 const note=(s,x,y,size=1.524)=>elements.push(`(text ${q(s)} (at ${x} ${y} 0) (effects (font (size ${size} ${size})) (justify left)) (uuid ${uid()}))`);
 note("CH-04 / Rev A   |   Discrete Collatz successor   |   DRAFT",20.32,15.24,2.54);
 note("U1: low adder  /  U2: high adder  /  U3 + U4: parity selection",20.32,25.4);
 note("INPUT SWITCHES AND PULLDOWNS",20.32,96.52);
 note("POWER DECOUPLING: C1–C4 near U1–U4; C5 at supply entry",20.32,162.56);
 note("BINARY OUTPUT INDICATORS: Y0 (LSB) through Y5 (MSB)",20.32,200.66);
 for(const p of all){
   const t=types[p.k],[x,y]=pos[p.ref];if(p.pins.length!==t.names.length)throw Error(p.ref);
   const top=t.dip?15.24:t.connector?2.54*Math.ceil(t.names.length/2)+2.54:5.08;
   const id=uid(), prop=(name,value,px,py,e)=>`(property ${q(name)} ${q(value)} (at ${fmt(px)} ${fmt(py)} 0) ${e})`;
   elements.push(`(symbol (lib_id ${q("CH:"+p.k)}) (at ${x} ${y} 0) (unit 1) (exclude_from_sim no) (in_bom ${t.flag?"no":"yes"}) (on_board ${t.flag?"no":"yes"}) (dnp no) (uuid ${id}) ${prop("Reference",p.ref,x,y-top-2.54,t.flag?hide:`(effects ${font})`)} ${prop("Value",p.part,x,y-top,`(effects ${font})`)} ${prop("Footprint",p.footprint,x,y,hide)} ${prop("Datasheet",p.part==="CD74HC283"?"https://www.ti.com/lit/ds/symlink/cd74hc283.pdf":p.part==="SN74HC157"?"https://www.ti.com/lit/ds/symlink/sn74hc157.pdf":"",x,y,hide)} ${geom(t).map(g=>`(pin ${q(g.p)} (uuid ${uid()}))`).join(" ")} (instances (project "collatz-hard" (path ${q("/"+root)} (reference ${q(p.ref)}) (unit 1)))))`);
   for(const g of geom(t)){
      const net=p.pins[g.p-1],px=fmt(x+g.x),py=fmt(y-g.y),lx=fmt(x+g.x+g.side*5.08);
      if(net===null){elements.push(`(no_connect (at ${px} ${py}) (uuid ${uid()}))`);continue;}
      elements.push(`(wire (pts (xy ${px} ${py}) (xy ${lx} ${py})) (stroke (width 0) (type default)) (uuid ${uid()}))`);
      elements.push(`(label ${q(net)} (at ${lx} ${py} ${g.side===-1?0:180}) (effects ${font} (justify ${g.side===-1?"left":"right"} bottom)) (uuid ${uid()}))`);
   }
 }
 const library=`(kicad_symbol_lib (version 20231120) (generator "collatz-hard")\n${Object.entries(types).map(([k,t])=>sym(k,t,false)).join("\n")}\n)\n`;
 const schematic=`(kicad_sch (version 20231120) (generator "collatz-hard") (uuid ${root}) (paper "A3")\n(lib_symbols\n${Object.entries(types).map(([k,t])=>sym(k,t,true)).join("\n")}\n)\n${elements.join("\n")}\n(sheet_instances (path "/" (page "1")))\n)\n`;
 return {library,schematic};
}
const file = name => new URL(name,import.meta.url);
const out=generate(JSON.parse(readFileSync(file("netlist.json"),"utf8")));
writeFileSync(file("collatz-hard.kicad_sch"),out.schematic);
writeFileSync(file("CH.kicad_sym"),out.library);
