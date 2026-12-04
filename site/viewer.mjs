const canvas=document.querySelector('#mesh-view'), status=document.querySelector('#mesh-status'),ctx=canvas.getContext('2d');
let mesh, yaw=.55,pitch=.65,zoom=1,drag=null;
function draw(){
 if(!mesh||!ctx)return;
 const w=canvas.width,h=canvas.height,scale=Math.min(w,h)*.007*zoom;
 const c=Math.cos(yaw),s=Math.sin(yaw),a=Math.cos(pitch),b=Math.sin(pitch);
 const pts=mesh.vertices.map(([x,y,z])=>{const u=c*x-s*y,v=s*x+c*y;return [u,a*v-b*z,b*v+a*z]});
 const faces=mesh.faces.map(f=>({f,z:f.reduce((t,i)=>t+pts[i][2],0)/3})).sort((a,b)=>a.z-b.z);
 ctx.clearRect(0,0,w,h);
 for(const {f} of faces){const [p,q,r]=f.map(i=>pts[i]);const ux=q[0]-p[0],uy=q[1]-p[1],uz=q[2]-p[2],vx=r[0]-p[0],vy=r[1]-p[1],vz=r[2]-p[2];const nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx,mag=Math.hypot(nx,ny,nz)||1;const light=.35+.65*Math.abs((nx*.2-ny*.4+nz*.89)/mag);ctx.fillStyle='rgb('+[100,165,130].map(v=>Math.round(v*light)).join(',')+')';ctx.beginPath();f.forEach((i,j)=>{const [x,y]=pts[i];if(j===0)ctx.moveTo(w/2+x*scale,h/2-y*scale);else ctx.lineTo(w/2+x*scale,h/2-y*scale)});ctx.closePath();ctx.fill();}
}
function rotate(dx,dy){yaw+=dx;pitch=Math.max(-1.55,Math.min(1.55,pitch+dy));draw();}
canvas.addEventListener('pointerdown',e=>{drag=[e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId);});
canvas.addEventListener('pointermove',e=>{if(drag){rotate((e.clientX-drag[0])*.008,(e.clientY-drag[1])*.008);drag=[e.clientX,e.clientY];}});
for(const ev of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(ev,()=>drag=null);
document.querySelectorAll('[data-orbit]').forEach(b=>b.addEventListener('click',()=>{switch(b.dataset.orbit){case 'left':rotate(-.2,0);break;case 'right':rotate(.2,0);break;case 'up':rotate(0,.2);break;case 'down':rotate(0,-.2);break;case 'in':zoom=Math.min(2,zoom*1.15);draw();break;case 'out':zoom=Math.max(.5,zoom/1.15);draw();break;case 'reset':yaw=.55;pitch=.65;zoom=1;draw();}}));
try{const response=await fetch('mesh.json');if(!response.ok)throw Error('Mesh unavailable');mesh=await response.json();if(!mesh.vertices?.length||!mesh.faces?.length)throw Error('Empty mesh');canvas.hidden=false;status.textContent='Actual STEP geometry · monochrome surface view · drag to rotate';draw();}catch(e){status.textContent='Interactive geometry unavailable; use the native renders or STEP download.';}
