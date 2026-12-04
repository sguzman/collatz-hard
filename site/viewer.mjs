const canvas=document.querySelector('#mesh-view'),status=document.querySelector('#mesh-status');
let gl,program,count=0,yaw=.55,pitch=.65,zoom=1,drag=null,pending=false;
function shader(type,source){const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));return s;}
function init(mesh){
 gl=canvas.getContext('webgl2',{antialias:true,preserveDrawingBuffer:true});
 if(!gl)throw Error('WebGL2 unavailable');
 program=gl.createProgram();
 gl.attachShader(program,shader(gl.VERTEX_SHADER,`#version 300 es
 in vec3 position;in vec3 normal;in vec3 color;uniform mat3 rotation;uniform vec2 scale;out vec3 rgb;out vec3 n;
 void main(){vec3 p=rotation*position;gl_Position=vec4(p.xy*scale,-p.z/150.0,1.0);n=rotation*normal;rgb=color;}`));
 gl.attachShader(program,shader(gl.FRAGMENT_SHADER,`#version 300 es
 precision highp float;in vec3 rgb;in vec3 n;out vec4 frag;void main(){float light=.48+.52*max(0.0,dot(normalize(n),normalize(vec3(-.35,.5,1.0))));frag=vec4(clamp(rgb*light,0.0,1.0),1.0);}`));
 gl.linkProgram(program);if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));gl.useProgram(program);
 const data=new Float32Array(mesh.faces.length*27);let k=0;
 for(const [i,f] of mesh.faces.entries()){const [p,q,r]=f.map(j=>mesh.vertices[j]);const u=q.map((v,j)=>v-p[j]),v=r.map((v,j)=>v-p[j]);const n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],mag=Math.hypot(...n)||1;for(const pt of [p,q,r]){data.set(pt,k);data.set(n.map(x=>x/mag),k+3);data.set(mesh.colors[i],k+6);k+=9;}}
 const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);
 for(const [name,offset] of [['position',0],['normal',12],['color',24]]){const loc=gl.getAttribLocation(program,name);gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,3,gl.FLOAT,false,36,offset);}
 count=mesh.faces.length*3;gl.enable(gl.DEPTH_TEST);gl.clearColor(.035,.05,.04,1);
}
function draw(){pending=false;if(!gl||!count)return;const w=canvas.width,h=canvas.height,c=Math.cos(yaw),s=Math.sin(yaw),a=Math.cos(pitch),b=Math.sin(pitch),scale=Math.min(w,h)*.014*zoom;
 gl.viewport(0,0,w,h);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniformMatrix3fv(gl.getUniformLocation(program,'rotation'),false,new Float32Array([c,a*s,b*s,-s,a*c,b*c,0,-b,a]));gl.uniform2f(gl.getUniformLocation(program,'scale'),scale/w,scale/h);gl.drawArrays(gl.TRIANGLES,0,count);}
function schedule(){if(!pending){pending=true;requestAnimationFrame(draw);}}
function rotate(dx,dy){yaw+=dx;pitch=Math.max(-1.55,Math.min(1.55,pitch+dy));schedule();}
canvas.addEventListener('pointerdown',e=>{drag=[e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId);});
canvas.addEventListener('pointermove',e=>{if(drag){rotate((e.clientX-drag[0])*.008,(e.clientY-drag[1])*.008);drag=[e.clientX,e.clientY];}});
for(const ev of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(ev,()=>drag=null);
document.querySelectorAll('[data-orbit]').forEach(b=>b.addEventListener('click',()=>{switch(b.dataset.orbit){case 'left':rotate(-.2,0);break;case 'right':rotate(.2,0);break;case 'up':rotate(0,.2);break;case 'down':rotate(0,-.2);break;case 'in':zoom=Math.min(2,zoom*1.15);schedule();break;case 'out':zoom=Math.max(.5,zoom/1.15);schedule();break;case 'reset':yaw=.55;pitch=.65;zoom=1;schedule();}}));
try{const response=await fetch('mesh.json');if(!response.ok)throw Error('Mesh unavailable');const mesh=await response.json();if(!mesh.vertices?.length||mesh.colors?.length!==mesh.faces?.length)throw Error('Incomplete mesh');init(mesh);canvas.hidden=false;status.textContent='Actual STEP geometry · illustrative component colors · WebGL 2 · drag to rotate';draw();}catch(e){status.textContent='Interactive geometry unavailable; use the native renders or STEP download.';console.warn(e);}
