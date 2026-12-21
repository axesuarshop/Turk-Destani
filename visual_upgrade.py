from pathlib import Path
p=Path('proje/Turk_Destani_Android_Kaynak/app/src/main/assets/index.html')
s=p.read_text().replace('v0.2','v0.3').replace('padding:12px}h2','padding:40px 12px 24px}h2').replace('width="540" height="960"','width="1080" height="1920"').replace('g.clearRect(0,0,540,960);g.save();','g.setTransform(2,0,0,2,0,0);g.clearRect(0,0,540,960);g.save();').replace('${k} <select','${({state:"Sağlık durumu",face:"Yüz ifadesi",wear:"Kıyafet",weapon:"Ekipman",scene:"Mekân",move:"Hareket"})[k]||k} <select')
s=s.replace("function actor(t)", """function scenery(t){
const fire=s.scene==='Yanan oba',forest=s.scene==='Orman',snow=s.scene==='Zirve',gate=s.scene==='Eşik';
if(gate)return;
for(let i=0;i<9;i++){let x=i*76-40,y=290+(i%3)*42;path('M'+x+' '+(y+35)+'q-12 -18 18 -23q8 -27 32 -12q25 -15 40 13q27 0 25 22Z',fire?'#b58b7860':'#f4e9d77a',null)}
for(let i=0;i<5;i++){let x=i*145-75,y=350+(i%2)*60;path('M'+x+' '+(y+200)+'l100 -200 110 200Z',snow?'#a4b9c5':'#81969b',null);path('M'+(x+65)+' '+(y+70)+'l35 -70 40 73 -22 -12 -15 10 -15 -14Z','#e3e4d9',null)}
path('M0 590Q100 520 230 580T540 560V730H0Z',forest?'#42654e':'#89966a',null);
if(s.scene==='Oba'||fire){for(let i=0;i<3;i++){let x=25+i*180,y=620;g.save();g.translate(x,y);oval(60,76,76,12,'#4e45364d',null);path('M0 0Q8 -65 60 -73Q112 -65 120 0V65Q60 77 0 65Z',fire?'#675046':'#d9c5a0');path('M0 0Q60 12 120 0L120 13Q60 25 0 13Z','#95694a');for(let j=1;j<6;j++)line(j*20,15,j*20,62,'#a38a694f',1);path('M43 68V20Q60 9 77 20V68Z','#4c382c');path('M48 66V24H72V66Z','#826043');line(60,-73,60,-88,'#584636',3);if(fire){for(let j=0;j<5;j++){let a=j*23;path('M'+a+' 5q-12 -25 9 '+(-45-Math.sin(t*5+j)*20)+'q22 34 12 50Z','#e88a39',null);oval(a, -75-j*10,20+j*3,18,'#57484c55',null)}}g.restore()}}
if(forest){for(let i=0;i<9;i++){let x=i*72-20;line(x,420,x,700,'#594638',18);for(let j=0;j<3;j++)path('M'+(x-65+j*8)+' '+(540-j*55)+'L'+x+' '+(340-j*30)+'L'+(x+65-j*8)+' '+(540-j*55)+'Z',j%2?'#42634b':'#35543f','#304c39',2)}}
for(let i=0;i<75;i++){let x=(i*137)%540,y=740+(i*73)%210;line(x,y,x+4,y-7,'#827b50',1.5);if(i%3===0)oval(x+8,y,5,2,'#8f8068',null)}
}
function actor(t)""")
s=s.replace('bg(clock);actor(clock);','bg(clock);scenery(clock);actor(clock);')
s=s.replace("path('M-37 -88H37V-78H-37Z'","for(let j=0;j<5;j++){let y=-130+j*8;if(s.wear==='Zırh'){for(let k=0;k<5;k++){let x=-25+k*10;path('M'+x+' '+y+'h9v8l-4 3 -5 -3Z','#929b9a','#50595b',1)}}}line(-28,-133,-35,-94,'#ffffff35',2);line(29,-132,35,-94,'#263c39',2);path('M-37 -88H37V-78H-37Z'")
s=s.replace("oval(0,-171,40,42,'#e4bb93');","oval(-39,-169,7,11,'#d5a47d');oval(39,-169,7,11,'#d5a47d');oval(0,-171,40,42,'#e4bb93');oval(-27,-157,8,4,'#d8998055',null);oval(27,-157,8,4,'#d8998055',null);")
s=s.replace("let sad=s.face", "path('M-34 -191Q-25 -217 8 -213Q-13 -205 -23 -190Z','#675044',null);path('M10 -213Q32 -210 36 -191L25 -199Z','#584238',null);let sad=s.face")
s=s.replace("oval(i*17+2,-170,5.5,6,'#29211e',null)","oval(i*17+2,-170,5.5,6,'#29211e',null);oval(i*17+4,-173,2,2,'#fff',null)")
p.write_text(s)

s=p.read_text().replace('v0.3','v0.4')
s=s.replace("sel('state',['Sağlıklı','Yaralı','Ölü','Eşik dönüşü'])","sel('state',['Sağlıklı','Yaralı','Ağır yaralı','Ölü','Eşik dönüşü'])")
s=s.replace("sel('wear',['Oba','Yolcu','Zırh'])","sel('wear',['Oba','Yolcu','Zırh','Kaftan'])")
s=s.replace("sel('weapon',['Yok','Kılıç','Yay','Kalkan'])","sel('weapon',['Yok','Kılıç','Yay','Kalkan','Mızrak','Balta','Asa'])")
s=s.replace("let cloth=s.wear", "let cloth=s.wear")
s=s.replace(":'#53736c';for(let i",":s.wear==='Kaftan'?'#783d38':'#53736c';for(let i")
s=s.replace("path('M-30 -135Q0 -150 30 -135L42 -65Q0 -52 -42 -65Z',cloth);","""if(s.wear==='Kaftan'||s.wear==='Yolcu'){path('M-29 -140Q-48 -130 -48 -65L-58 -25Q0 -8 58 -25L40 -130Z','#493d35');}path('M-30 -135Q0 -150 30 -135L42 -65Q0 -52 -42 -65Z',cloth);path('M-36 -72Q0 -61 36 -72L39 -65Q0 -53 -39 -65Z','#b79761');for(let j=-28;j<30;j+=14){path('M'+j+' -70l5 -4 5 4 -5 4Z','#493c30',null)}""")
s=s.replace("if(i===1&&s.weapon==='Yay')","""if(i===1&&['Mızrak','Balta','Asa'].includes(s.weapon)){line(0,75,0,-58,'#49342a',7);line(-1,70,-1,-55,'#aa8053',2);if(s.weapon==='Mızrak')path('M0 -85L-10 -57L0 -46L10 -57Z','#c3d0d2');if(s.weapon==='Balta')path('M0 -58Q25 -72 32 -57L32 -30Q14 -32 0 -45Z','#aebdc1');if(s.weapon==='Asa'){oval(0,-62,11,13,'#bc9859');oval(0,-62,5,7,'#77a8a0')}}if(i===1&&s.weapon==='Yay')""")
s=s.replace("if(s.state==='Yaralı'||dead)","if(s.state==='Ağır yaralı'){path('M-25 -122L-10 -115L-18 -97L-32 -106Z','#713d35',null);line(18,-181,28,-166,'#a14d40',3)}if(s.state==='Yaralı'||s.state==='Ağır yaralı'||dead)")
s=s.replace("if(dead||happy){","if(dead||happy||Math.sin(t*1.7)>0.995){")
s=s.replace("else if(happy)path","else if(s.face==='Şaşkın'||s.face==='Korkmuş')oval(0,-145,7,8,'#713e36');else if(happy)path")
s=s.replace("g.fillText(titles[s.episode],270,44);","g.fillText(titles[s.episode],270,44);")
p.write_text(s)
# Verify script syntax before packaging
import re, subprocess, tempfile
js=re.search(r'<script>(.*?)</script>',s,re.S).group(1)
with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
    tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.4','v0.5')
# Independent vector gallery; does not modify story canon.
gallery="""<section id="artGallery"><h3>Destan görsel kütüphanesi</h3><select id="artChoice"><option>Aru</option><option>Alçin</option><option>Temür</option><option>Kül Yutan Kargan</option><option>Köklerarası Bekçi</option><option>Eşik</option><option>Kül Vadisi</option></select><svg id="artPreview" viewBox="0 0 540 360" style="width:100%;background:#25383e;border-radius:12px"></svg><small>Özgün tasarım adayları — hikâye kanonu değildir.</small></section>"""
s=s.replace('</body>',gallery+'</body>') if '</body>' in s else s+gallery
script="""<script>
(function(){
const el=document.getElementById('artChoice'),v=document.getElementById('artPreview');
const base='<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#304b60"/><stop offset="1" stop-color="#d3b58b"/></linearGradient></defs><rect width="540" height="360" fill="url(#sky)"/><path d="M0 250L95 100 170 220 280 65 430 240 540 120V360H0Z" fill="#65787a"/><path d="M0 280Q130 210 270 280T540 270V360H0Z" fill="#52604b"/>';
function human(color,hair,beard){return '<g stroke="#302925" stroke-width="3" stroke-linejoin="round"><ellipse cx="270" cy="326" rx="65" ry="10" fill="#252d29" opacity=".4"/><path d="M235 244L232 312 255 318 270 260 285 318 308 312 305 244Z" fill="#51463b"/><path d="M232 306L255 306 258 325 220 325Z M285 306H308L320 325H282Z" fill="#302a26"/><path d="M230 154Q270 140 310 154L332 246Q270 265 208 246Z" fill="'+color+'"/><path d="M230 160Q205 160 192 218L210 230 237 186M310 160Q335 160 348 218L330 230 303 186" fill="'+color+'"/><circle cx="202" cy="226" r="11" fill="#d6a77e"/><circle cx="338" cy="226" r="11" fill="#d6a77e"/><path d="M214 229Q270 242 326 229L328 240Q270 253 212 240Z" fill="#59412f"/><rect x="260" y="232" width="20" height="14" rx="2" fill="#d6ad60"/><path d="M235 155L270 192 305 155" fill="none" stroke="#d2ad71" stroke-width="6"/><ellipse cx="270" cy="109" rx="49" ry="51" fill="#e3b68c"/><path d="M220 113Q205 43 270 49Q332 45 320 113L302 84 274 95 250 79Z" fill="'+hair+'"/><ellipse cx="252" cy="110" rx="13" ry="15" fill="#fff"/><ellipse cx="289" cy="110" rx="13" ry="15" fill="#fff"/><circle cx="254" cy="111" r="7" fill="#302925"/><circle cx="287" cy="111" r="7" fill="#302925"/><path d="M239 91L260 96M280 96L301 91M268 116L264 126 273 128" fill="none"/>'+(beard?'<path d="M225 126Q270 150 315 126Q310 177 270 180Q230 177 225 126Z" fill="'+hair+'"/>':'')+'<path d="M258 143Q270 149 282 143" fill="none"/></g>'}
const kargan='<g stroke="#322d2b" stroke-width="4"><path d="M190 220L150 315 205 320 240 260 300 260 335 320 390 315 350 220Z" fill="#54433d"/><path d="M200 115Q270 80 340 115L365 245Q270 290 175 245Z" fill="#756052"/><path d="M205 130L140 160 105 260 145 275 215 210M335 130L400 160 435 260 395 275 325 210" fill="#59463d"/><path d="M220 110Q170 90 180 35L235 82M320 110Q370 90 360 35L305 82" fill="#c6ad83"/><path d="M215 95Q270 65 325 95L315 160 270 185 225 160Z" fill="#473b35"/><path d="M230 116L260 128 233 136ZM310 116L280 128 307 136Z" fill="#ffb44c"/><path d="M270 185L250 220 280 235 260 263" fill="none" stroke="#e98b39" stroke-width="7"/></g>';
const tree='<g stroke="#382e28" stroke-width="5"><path d="M220 320L235 250 205 185 120 140 90 70 155 120 220 145 230 65 270 25 285 125 340 90 390 40 375 135 325 185 305 250 340 320 285 300 270 260 250 310Z" fill="#66533e"/><path d="M230 165L255 178 230 190ZM310 165L285 178 310 190Z" fill="#a7dfae"/><path d="M250 220Q270 205 290 220" fill="none"/><path d="M240 260L260 230M290 260L280 230" stroke="#9b8159"/></g>';
function render(){let a=el.value;v.innerHTML=base+(a==='Aru'?human('#53766e','#392c26',false):a==='Alçin'?human('#864d48','#302723',false):a==='Temür'?human('#75634c','#8b8172',true):a==='Kül Yutan Kargan'?kargan:a==='Köklerarası Bekçi'?tree:a==='Eşik'?'<path d="M160 320V145Q270 10 380 145V320H330V160Q270 75 210 160V320Z" fill="#34434c" stroke="#a4c7c5" stroke-width="5"/><ellipse cx="270" cy="215" rx="60" ry="100" fill="#76b6b5" opacity=".5"/>':'<path d="M0 320L160 220 230 260 370 185 540 310V360H0Z" fill="#806b60"/><path d="M270 360L240 280 290 250 310 200" fill="none" stroke="#dc9759" stroke-width="9"/>');}el.onchange=render;render();
})();
</script>"""
s+=script
p.write_text(s)

s=p.read_text().replace('v0.5','v0.6')
s=s.replace('<small>Özgün tasarım adayları', '<div><label>Sahneye ekle <select id="castChoice"><option>Yok</option><option>Aru</option><option>Alçin</option><option>Temür</option><option>Kül Yutan Kargan</option><option>Köklerarası Bekçi</option></select></label><label>Hareket <select id="castMove"><option>Bekle</option><option>Yürü</option><option>Saldır</option><option>Düş</option></select></label></div><small>Özgün tasarım adayları')
s=s.replace("function render(){let a=el.value;v.innerHTML=base+(", "function artwork(a){return (")
s=s.replace("');}el.onchange=render;render();", "');}function render(){v.innerHTML=base+artwork(el.value);}el.onchange=render;render();")
# Expose transparent SVG art to canvas via cached images.
s=s.replace("el.onchange=render;render();", """el.onchange=render;render();
const cache={};const cast=document.getElementById('castChoice'),move=document.getElementById('castMove');
window.drawDestanCast=function(ctx,t){
 const a=cast.value;if(a==='Yok')return;
 if(!cache[a]){const im=new Image();cache[a]=im;im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="80 0 380 340" width="380" height="340">'+artwork(a)+'</svg>');}
 const im=cache[a];if(!im.complete||!im.naturalWidth)return;
 const boss=a==='Kül Yutan Kargan'||a==='Köklerarası Bekçi',w=boss?245:155,h=w*340/380;
 const mode=move.value,phase=t*4;
 ctx.save();ctx.translate(405+(mode==='Yürü'?Math.sin(phase)*28:mode==='Saldır'?-Math.abs(Math.sin(phase))*85:0),790+(mode==='Yürü'?Math.abs(Math.sin(phase*2))*-9:Math.sin(t*2)*2));
 if(mode==='Düş')ctx.rotate(Math.PI/2);else if(mode==='Saldır')ctx.rotate(-Math.abs(Math.sin(phase))*.16);
 ctx.drawImage(im,-w/2,-h,w,h);ctx.restore();
};
""")
# Integrate with the existing frame loop, not an overlay outside the video canvas.
needle='actor(clock);'
assert needle in s, 'Main actor frame hook missing'
s=s.replace(needle,needle+'if(window.drawDestanCast)window.drawDestanCast(g,clock);',1)
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.6','v0.7')
s=s.replace('<option>Saldır</option><option>Düş</option></select></label></div><small>', '<option>Saldır</option><option>Düş</option><option>Düello</option></select></label></div><small>')
# Canvas rig with independent shoulder, elbow, hip and knee transforms.
rig="""<script>
(function(){
const old=window.drawDestanCast;
function limb(c,x,y,a,b,l1,l2,color,width,hand){
 c.save();c.translate(x,y);c.rotate(a);
 c.lineCap='round';c.lineJoin='round';
 function seg(len,col,w){c.strokeStyle='#302923';c.lineWidth=w+4;c.beginPath();c.moveTo(0,0);c.lineTo(0,len);c.stroke();c.strokeStyle=col;c.lineWidth=w;c.stroke();}
 seg(l1,color,width);c.translate(0,l1);c.rotate(b);seg(l2,color,width*.85);c.translate(0,l2);
 c.fillStyle=hand?'#d9ae87':'#392d28';c.beginPath();c.ellipse(0,0,hand?6:10,hand?7:5,0,0,Math.PI*2);c.fill();
 if(hand===2){c.rotate(-.6);c.fillStyle='#c8d6d8';c.strokeStyle='#393c40';c.lineWidth=2;c.beginPath();c.moveTo(-4,0);c.lineTo(-4,-55);c.lineTo(0,-66);c.lineTo(4,-55);c.lineTo(4,0);c.closePath();c.fill();c.stroke();c.fillStyle='#ad8b50';c.fillRect(-11,-4,22,5);}
 c.restore();
}
function person(c,x,y,t,mode,color,hair,beard,flip){
 const walk=mode==='Yürü',fight=mode==='Saldır'||mode==='Düello',p=t*5,sw=walk?Math.sin(p)*.6:0,hit=fight?Math.max(0,Math.sin(p)):0;
 c.save();c.translate(x,y);c.scale(flip?-1:1,1);if(mode==='Düş')c.rotate(1.48);
 c.translate(0,walk?-Math.abs(Math.sin(p))*5:Math.sin(t*2)*1.5);
 c.fillStyle='#292a2744';c.beginPath();c.ellipse(0,0,35,7,0,0,7);c.fill();
 limb(c,-13,-53,sw,Math.max(0,-sw),25,24,'#51443a',15,0);limb(c,13,-53,-sw,Math.max(0,sw),25,24,'#51443a',15,0);
 c.strokeStyle='#302923';c.lineWidth=3;c.fillStyle=color;c.beginPath();c.moveTo(-23,-113);c.quadraticCurveTo(0,-122,23,-113);c.lineTo(32,-46);c.quadraticCurveTo(0,-36,-32,-46);c.closePath();c.fill();c.stroke();
 c.strokeStyle='#c9a46a';c.lineWidth=3;c.beginPath();c.moveTo(-17,-114);c.lineTo(0,-91);c.lineTo(17,-114);c.moveTo(0,-91);c.lineTo(0,-48);c.stroke();
 c.fillStyle='#594130';c.fillRect(-29,-65,58,9);c.fillStyle='#c9a46a';c.fillRect(-6,-66,12,11);
 for(let j=-22;j<=22;j+=11){c.save();c.translate(j,-48);c.rotate(Math.PI/4);c.strokeStyle='#c9a46a';c.lineWidth=1.5;c.strokeRect(-3,-3,6,6);c.restore();}
 limb(c,-22,-109,-sw-.15, .25,22,20,color,13,1);limb(c,22,-109,sw+hit*1.7,.2+hit*.6,22,20,color,13,fight?2:1);
 c.fillStyle='#e2b68e';c.strokeStyle='#302923';c.lineWidth=3;c.beginPath();c.ellipse(0,-145,30,32,0,0,7);c.fill();c.stroke();
 c.fillStyle=hair;c.beginPath();c.moveTo(-30,-143);c.quadraticCurveTo(-38,-185,0,-180);c.quadraticCurveTo(35,-182,30,-143);c.lineTo(17,-162);c.lineTo(0,-155);c.lineTo(-16,-165);c.closePath();c.fill();c.stroke();
 for(const i of [-1,1]){c.fillStyle='#fff';c.beginPath();c.ellipse(i*11,-145,8,Math.sin(t*1.7)>.995?1:9,0,0,7);c.fill();c.fillStyle='#322922';c.beginPath();c.arc(i*11+2,-145,4,0,7);c.fill();}
 if(beard){c.fillStyle=hair;c.beginPath();c.moveTo(-26,-134);c.quadraticCurveTo(0,-119,26,-134);c.quadraticCurveTo(0,-98,-26,-134);c.fill();}
 c.strokeStyle='#70463a';c.lineWidth=2;c.beginPath();c.moveTo(-7,-127);c.quadraticCurveTo(0,-123,7,-127);c.stroke();c.restore();
}
window.drawDestanCast=function(c,t){
 const a=document.getElementById('castChoice').value,m=document.getElementById('castMove').value;
 const colors={Aru:['#53766e','#392c26'],Alçin:['#864d48','#302723'],Temür:['#75634c','#8b8172']};
 if(colors[a])person(c,405-(m==='Düello'?Math.max(0,Math.sin(t*5))*45:0),790,t,m,...colors[a],a==='Temür',true);else if(old)old(c,t);
 if(m==='Düello'&&a!=='Yok'){c.save();const q=Math.max(0,Math.sin(t*5));c.strokeStyle='rgba(255,220,140,'+q+')';c.lineWidth=3;for(let i=0;i<7;i++){let z=i*.9;c.beginPath();c.moveTo(330,690);c.lineTo(330+Math.cos(z)*q*30,690+Math.sin(z)*q*30);c.stroke();}c.restore();}
};
})();
</script>"""
s+=rig
# Additional depth and foreground foliage in existing scene renderer.
s=s.replace("for(let i=0;i<75;i++){", """for(let i=0;i<12;i++){let x=(i*113)%540,y=720+(i*31)%210;path('M'+x+' '+y+'q-12 -8 -4 -18q10 3 12 12q10 -15 17 -8q-3 12 -25 14Z',forest?'#344d39':'#777c50',null);}for(let i=0;i<75;i++){""")
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.7','v0.8')
s=s.replace('<label>Hareket <select id="castMove">','<label>Kamera <select id="cinema"><option>Genel</option><option>Yakın</option><option>Otomatik</option></select></label><label>Hareket <select id="castMove">')
s=s.replace('actor(clock);if(window.drawDestanCast)window.drawDestanCast(g,clock);','if(window.destanShot)window.destanShot(g,clock,()=>actor(clock));else {actor(clock);if(window.drawDestanCast)window.drawDestanCast(g,clock);}')
s+="""<script>
(function(){
const previous=window.drawDestanCast;
function shape(c,d,fill,stroke='#302c29'){c.fillStyle=fill;c.strokeStyle=stroke;c.lineWidth=3;const p=new Path2D(d);c.fill(p);c.stroke(p);}
function beast(c,a,t,x,y,attack,recoil){
 c.save();c.translate(x+recoil*12,y);c.scale(-1,1);c.rotate(attack*.12-recoil*.1);
 const tree=a==='Köklerarası Bekçi',body=tree?'#65533d':'#65504a',light=tree?'#987d50':'#92766a';
 for(const i of [-1,1]){c.save();c.translate(i*26,-55);c.rotate(i*.14+Math.sin(t*4+i)*.12);shape(c,'M-17 0L17 0 23 48 -25 48Z',body);c.restore();}
 shape(c,'M-50 -146Q0 -175 50 -146L65 -55Q0 -20 -65 -55Z',body);
 for(const i of [-1,1]){c.save();c.translate(i*48,-135);c.rotate(i*(.22+attack*1.35));shape(c,'M-17 0Q0 -10 17 0L22 55 -22 55Z',light);c.translate(0,52);c.rotate(i*attack*.6);shape(c,'M-20 0L20 0 27 44 -25 44Z',body);c.restore();}
 shape(c,'M-40 -180L-55 -225 -17 -195 17 -195 55 -225 40 -180 35 -145 0 -130 -35 -145Z',body);
 shape(c,'M-30 -173L-7 -163 -29 -156Z',tree?'#b4df93':'#ffc05c');shape(c,'M30 -173L7 -163 29 -156Z',tree?'#b4df93':'#ffc05c');
 for(let i=0;i<5;i++){let y=-135+i*16;shape(c,'M-15 '+y+'l20 8 -10 10 20 5',light,tree?'#a18b58':'#e68b42');}
 c.restore();
}
window.destanShot=function(c,t,hero){
 const cast=document.getElementById('castChoice'),mode=document.getElementById('castMove'),cam=document.getElementById('cinema');
 if(!cast||!mode){hero();return;}
 const duel=mode.value==='Düello',phase=((t%4)+4)%4;
 const strike=Math.max(0,1-Math.abs(phase-.85)*3),counter=Math.max(0,1-Math.abs(phase-2.65)*3);
 const z=cam&&cam.value==='Yakın'?1.22:cam&&cam.value==='Otomatik'?1+.17*Math.pow(Math.sin(t*.65),2):1;
 c.save();c.translate(270,690);c.scale(z,z);c.translate(-270,-690);
 c.save();if(duel)c.translate(strike*36-counter*12,0);hero();c.restore();
 if(['Kül Yutan Kargan','Köklerarası Bekçi'].includes(cast.value)&&mode.value!=='Düş')beast(c,cast.value,t,405-counter*55,790,duel?counter:mode.value==='Saldır'?Math.max(0,Math.sin(t*4)):0,strike);
 else if(previous)previous(c,t);
 if(duel){const q=Math.max(strike,counter);c.strokeStyle='rgba(255,224,151,'+q+')';c.lineWidth=3;for(let i=0;i<9;i++){const a=i*.7;c.beginPath();c.moveTo(320,680);c.lineTo(320+Math.cos(a)*q*38,680+Math.sin(a)*q*38);c.stroke();}}
 c.restore();
};
})();
</script>"""
s=s.replace("if(gate)return;", """if(gate){let haze=g.createRadialGradient(270,480,20,270,480,320);haze.addColorStop(0,'#82c4bf');haze.addColorStop(1,'#172332');g.fillStyle=haze;g.fillRect(0,0,540,960);for(let i=0;i<5;i++){let x=35+i*112;path('M'+x+' 700v-250q35 -100 70 0v250Z','#283b46','#59777a',3);}for(let i=0;i<35;i++){oval((i*137+t*8)%540,200+(i*79)%600,2,2,'#c6e8df',null);}return;}""")
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.8','v0.9')
# Extend selectable cast without assigning unverified appearances to story canon.
humans=['Kargın','Tulu','Barskan','Koray','Bögü','Kutalmış','Ayaz Karahan']
bosses=['Çorak Alaz Muhafızı','Kırık Taşın Gözü','Yelbegenin Yedinci Gölgesi','Kara Yankı','Zirve Yarması','Sargun']
names=humans+bosses
for key in ['artChoice','castChoice']:
    s=re.sub(r'(<select id="'+key+r'">)(.*?)(</select>)',lambda m:m[1]+m[2]+''.join('<option>'+n+'</option>' for n in names)+m[3],s,count=1,flags=re.S)
s+="""<script>
(function(){
const prior=window.destanShot;
const profiles={
'Kargın':['#73604b','#49372b',1.05,1], 'Tulu':['#586a78','#a59b89',.87,1],
'Barskan':['#763f39','#292522',1.12,0], 'Koray':['#a1804e','#49392d',.95,0],
'Bögü':['#555b75','#b3aaa0',.9,1], 'Kutalmış':['#665078','#302a2b',1.03,1],
'Ayaz Karahan':['#394d60','#22262d',1.16,0]};
const monsters={
'Çorak Alaz Muhafızı':['#98523b','#ffc06b',0],
'Kırık Taşın Gözü':['#727c83','#9fe0e8',1],
'Yelbegenin Yedinci Gölgesi':['#4c465f','#bd9de7',2],
'Kara Yankı':['#323744','#a8b4de',3],
'Zirve Yarması':['#8399a6','#e5f4ff',4],
'Sargun':['#4b344b','#f0a0ae',5]};
function P(c,d,f,st='#29262a',w=3){const p=new Path2D(d);c.fillStyle=f;c.strokeStyle=st;c.lineWidth=w;c.fill(p);c.stroke(p);}
function E(c,x,y,rx,ry,f){c.fillStyle=f;c.beginPath();c.ellipse(x,y,rx,ry,0,0,7);c.fill();}
function human(c,n,t){const [cloth,hair,size,beard]=profiles[n];c.scale(size,size);
 E(c,0,0,36,8,'#25252555');
 for(let i of [-1,1]){c.save();c.translate(i*15,-55);c.rotate(Math.sin(t*4)*i*.12);P(c,'M-10 0H10L13 48H-13Z','#493d35');P(c,'M-13 42H13L18 53H-16Z','#2d2826');c.restore();}
 P(c,'M-26 -120Q0 -135 26 -120L38 -43Q0 -32 -38 -43Z',cloth);
 P(c,'M-24 -118L0 -89 24 -118 17 -126 0 -101 -17 -126Z','#d0ad70');
 for(let i=-25;i<30;i+=10)P(c,'M'+i+' -48l4 -5 4 5 -4 5Z','#d0ad70',cloth,1);
 P(c,'M-34 -65H34V-56H-34Z','#50382d');P(c,'M-7 -67H7V-54H-7Z','#c5a15f');
 for(let i of [-1,1]){c.save();c.translate(i*25,-112);c.rotate(i*(.15+Math.max(0,Math.sin(t*4))* .35));P(c,'M-9 0H9L12 43H-12Z',cloth);E(c,0,45,8,9,'#d7a780');c.restore();}
 E(c,0,-151,n==='Barskan'?34:29,n==='Tulu'?36:31,'#e0b38b');
 P(c,n==='Bögü'?'M-36 -165Q0 -202 36 -165L40 -155H-40Z':'M-30 -151Q-39 -190 0 -185Q36 -185 30 -151L15 -168 0 -160 -15 -170Z',hair);
 for(let i of [-1,1]){E(c,i*11,-150,8,9,'#fff');E(c,i*11+1,-150,4,5,'#302722');}
 if(beard)P(c,'M-25 -137Q0 -122 25 -137Q20 -101 0 -105Q-20 -101 -25 -137Z',hair);
 if(n==='Ayaz Karahan')P(c,'M-35 -117L-47 -100 -28 -91 -15 -116Z M35 -117L47 -100 28 -91 15 -116Z','#a6afb4');
}
function monster(c,n,t){const [body,glow,k]=monsters[n];const pulse=Math.max(0,Math.sin(t*4));
 E(c,0,0,65,10,'#22222255');
 if(k===1){P(c,'M-65 -95L-80 -160 -35 -220 45 -215 80 -150 65 -80 0 -35Z',body);E(c,0,-145,37,24,glow);E(c,0,-145,14,19,'#20232a');return;}
 if(k===2||k===3){P(c,'M0 -220Q-65 -200 -45 -130L-90 -30 -25 -60 0 -10 25 -60 90 -30 45 -130Q65 -200 0 -220Z',body);E(c,-17,-175,9,5,glow);E(c,17,-175,9,5,glow);return;}
 for(let i of [-1,1]){c.save();c.translate(i*28,-65);c.rotate(i*.12);P(c,'M-20 0H20L26 60H-26Z',body);c.restore();}
 P(c,'M-48 -155Q0 -185 48 -155L60 -60Q0 -25 -60 -60Z',body);
 for(let i of [-1,1]){c.save();c.translate(i*45,-140);c.rotate(i*(.2+pulse*.65));P(c,'M-20 0H20L25 85H-25Z',body);c.restore();}
 P(c,k===4?'M-45 -180L-25 -240 0 -210 25 -240 45 -180 25 -145 -25 -145Z':'M-38 -180L-65 -225 -15 -195 15 -195 65 -225 38 -180 25 -145 -25 -145Z',body);
 E(c,-16,-174,9,5,glow);E(c,16,-174,9,5,glow);P(c,'M-8 -138L15 -115 -8 -90 18 -65',body,glow,4);
}
window.destanShot=function(c,t,hero){const a=document.getElementById('castChoice').value;if(!profiles[a]&&!monsters[a]){prior(c,t,hero);return;}const duel=document.getElementById('castMove').value==='Düello',q=duel?Math.max(0,Math.sin(t*3)):0;c.save();c.translate(q*35,0);hero();c.restore();c.save();c.translate(405-q*25,790);if(profiles[a])human(c,a,t);else monster(c,a,t);c.restore();};
const choice=document.getElementById('artChoice'),preview=document.getElementById('artPreview');const canvas=document.createElement('canvas');canvas.width=540;canvas.height=360;canvas.style.cssText='width:100%;border-radius:12px;display:none';preview.after(canvas);
choice.addEventListener('change',()=>{const a=choice.value,known=profiles[a]||monsters[a];canvas.style.display=known?'block':'none';preview.style.display=known?'none':'block';if(known){const c=canvas.getContext('2d');c.fillStyle='#394c50';c.fillRect(0,0,540,360);c.save();c.translate(270,320);if(profiles[a])human(c,a,0);else monster(c,a,0);c.restore();}});
})();
</script>"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.9','v0.10')
s=s.replace('<label>Kamera <select id="cinema">','<label>Mekân <select id="worldArt"><option>Mevcut</option><option>H1 Aşağı Oba</option><option>H2 Kül Vadisi</option><option>H3 Taşlı Yol</option><option>H4 Lanetli Orman</option><option>H5 Kayıp Koruluk</option><option>H6 Kutluşehir</option><option>H7 Zirve</option><option>Karakol</option><option>Taş Arşivi</option><option>Oba içi</option><option>Mağara</option></select></label><label>Işık <select id="worldLight"><option>Gündüz</option><option>Gün batımı</option><option>Gece</option></select></label><label>Kamera <select id="cinema">')
s=s.replace('function scenery(t){','function scenery(t){if(window.paintWorld&&window.paintWorld(g,t))return;',1)
s+="""<script>
(function(){
function poly(c,d,f,stroke){let p=new Path2D(d);c.fillStyle=f;c.fill(p);if(stroke){c.strokeStyle=stroke;c.lineWidth=2;c.stroke(p);}}
function ellipse(c,x,y,a,b,f){c.fillStyle=f;c.beginPath();c.ellipse(x,y,a,b,0,0,7);c.fill();}
function grad(c,y,h,a,b){let g=c.createLinearGradient(0,y,0,y+h);g.addColorStop(0,a);g.addColorStop(1,b);return g;}
function tree(c,x,y,h,kind,t){c.save();c.translate(x,y);c.scale(h/200,h/200);poly(c,'M-10 0L-5 -155 9 -155 15 0Z','#574537');for(let i=0;i<4;i++){let z=-65-i*35,w=65-i*10,dx=Math.sin(t*.8+x)*3;poly(c,'M'+(-w+dx)+' '+z+'L'+dx+' '+(z-85)+'L'+(w+dx)+' '+z+'Z',kind,'#33483c');}c.restore();}
window.paintWorld=function(c,t){const e=document.getElementById('worldArt');if(!e||e.value==='Mevcut')return false;const n=e.selectedIndex,l=document.getElementById('worldLight').selectedIndex;const night=l===2,dusk=l===1;
c.save();c.fillStyle=grad(c,0,650,night?'#111d36':dusk?'#784d69':'#668fa9',night?'#48536a':dusk?'#f0b27d':'#e4d9b6');c.fillRect(0,0,540,960);
ellipse(c,410,150,35,35,night?'#d7e3e8':'#f9dfa1');
if(night)for(let i=0;i<55;i++)ellipse(c,(i*137)%540,30+(i*73)%320,1,1,'#e1e8e9');
const palettes=[['#788c79','#61705a'],['#9a8275','#77645c'],['#84929a','#65716f'],['#536d62','#394f43'],['#7a9281','#526d58'],['#8b8a86','#766c5c'],['#b0c3ce','#859ba9']];
const p=palettes[Math.min(n-1,6)];for(let k=0;k<3;k++){let d='M0 620';for(let i=0;i<=9;i++)d+='L'+i*60+' '+(370+k*70+Math.sin(i*2.3+k)*95);d+='L540 760H0Z';poly(c,d,k===0?'#9ba9a9':p[k%2]);}
c.fillStyle=grad(c,600,360,p[0],p[1]);c.fillRect(0,600,540,360);poly(c,'M195 960Q300 760 260 620L300 620Q340 760 410 960Z','#b2a18a');
if(n===1){for(let i=0;i<4;i++){let x=10+i*135,y=630+(i%2)*35;c.save();c.translate(x,y);poly(c,'M0 0Q55 -110 110 0V65H0Z','#d6c09a','#65513d');poly(c,'M42 65V15H68V65Z','#554032');for(let j=1;j<5;j++)poly(c,'M'+j*20+' 0v65h2V0Z','#a68d68');c.restore();}}
if(n===2||n===7){for(let i=0;i<22;i++){let x=(i*137+t*12)%540,y=400+(i*83)%500;ellipse(c,x,y,2,2,n===7?'#eef4f5':'#e4a276');}if(n===7)for(let i=0;i<5;i++)poly(c,'M'+i*120+' 530l60 -130 60 130 -45 -30 -15 12 -15 -12Z','#e2ebed');}
if(n===3){poly(c,'M0 680H540V720H0Z','#7c9298');poly(c,'M0 680Q100 560 220 680L200 700Q100 610 0 700Z','#8b8980','#555b59');poly(c,'M320 680Q440 560 540 680V700Q440 610 340 700Z','#8b8980','#555b59');}
if(n===4||n===5){for(let i=0;i<10;i++)tree(c,i*65-20,700+(i%3)*30,230+(i%4)*45,n===4?'#304c43':'#52765a',t);if(n===5){ellipse(c,270,520,100,120,'#9cc4a344');for(let i=0;i<18;i++)ellipse(c,(i*97+t*5)%540,450+(i*71)%350,3,3,'#c6dfab');}}
if(n===6){for(let i=0;i<6;i++){let x=i*95,y=530+(i%2)*45;poly(c,'M'+x+' '+y+'h85v180h-85Z','#9c9587','#625e57');poly(c,'M'+(x-5)+' '+y+'l48 -55 48 55Z','#65564b');for(let j=0;j<3;j++)poly(c,'M'+(x+10+j*23)+' '+(y+35)+'h12v30h-12Z',night?'#e8b96c':'#555b59');}}
if(n>=8){c.fillStyle=grad(c,0,960,n===10?'#80664b':'#393e42','#645747');c.fillRect(0,0,540,960);for(let y=0;y<650;y+=55)for(let x=-30;x<540;x+=90)poly(c,'M'+(x+(y%110?40:0))+' '+y+'h86v51h-86Z',n===10?'#917353':'#55585a','#414345');poly(c,'M0 660H540V960H0Z','#776653');if(n===9){for(let x of [30,360]){poly(c,'M'+x+' 210h150v440h-150Z','#49382d');for(let y=250;y<650;y+=80){poly(c,'M'+x+' '+y+'h150v8h-150Z','#b08a58');for(let j=0;j<7;j++)poly(c,'M'+(x+j*20)+' '+(y-42)+'h15v40h-15Z',j%2?'#8d6550':'#a38d60');}}}else if(n===11){poly(c,'M0 0H540V660L440 520 380 160 270 110 150 190 90 550 0 660Z','#34383b');}else{poly(c,'M200 280Q270 200 340 280V660H200Z','#302b28');}for(let x of [100,440]){let glow=c.createRadialGradient(x,450,2,x,450,110);glow.addColorStop(0,'#ffbd6b88');glow.addColorStop(1,'#ffbd6b00');c.fillStyle=glow;c.fillRect(x-110,340,220,220);ellipse(c,x,450,8,15+Math.sin(t*8)*4,'#ffb85b');}}
if(night&&n<8){c.fillStyle='#17264055';c.fillRect(0,0,540,960);}c.restore();return true;};
})();
</script>"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.10','v0.11')
# Refine the existing vector renderers without replacing character identities.
s=s.replace("c.fillStyle='#e2b68e';c.strokeStyle", "c.fillStyle='#e2b68e';c.strokeStyle")
s=s.replace("c.fillStyle='#e2b68e';c.strokeStyle='#302923';", "const skin=c.createLinearGradient(-30,-145,30,-145);skin.addColorStop(0,'#b98262');skin.addColorStop(.48,'#f0c8a0');skin.addColorStop(1,'#d39a74');c.fillStyle=skin;c.strokeStyle='#302923';")
s=s.replace("E(c,0,-151,n==='Barskan'?34:29,n==='Tulu'?36:31,'#e0b38b');", """const skin=c.createLinearGradient(-34,-151,34,-151);skin.addColorStop(0,'#bc8868');skin.addColorStop(.5,'#efc49b');skin.addColorStop(1,'#d39c78');E(c,0,-151,n==='Barskan'?34:29,n==='Tulu'?36:31,skin);E(c,-21,-137,6,3,'#bd786655');E(c,21,-137,6,3,'#bd786655');""")
s=s.replace("E(c,i*11+1,-150,4,5,'#302722');", "E(c,i*11+1,-150,4,5,'#302722');E(c,i*11+2,-152,1.5,1.5,'#fff');")
s=s.replace("P(c,'M-34 -65H34V-56H-34Z','#50382d');", """for(let j=0;j<4;j++){let x=-23+j*15;P(c,'M'+x+' -85l3 18 2 -18Z','#30292322',cloth,1);}P(c,'M-34 -65H34V-56H-34Z','#50382d');""")
# Terrain details, deterministic placement to avoid flicker.
needle="if(night&&n<8){c.fillStyle='#17264055';"
assert needle in s
s=s.replace(needle,"""if(n<8){
for(let i=0;i<100;i++){let x=(i*137)%540,y=740+(i*73)%220,k=(y-700)/260;ellipse(c,x,y,2+k*4,1+k*1.5,n===7?'#dce7e9':n===2?'#54463e55':'#403c3255');}
if(n===1||n===4||n===5){for(let i=0;i<22;i++){let x=(i*97)%540,y=790+(i*43)%165,dx=Math.sin(t*1.8+i)*3;c.strokeStyle=n===4?'#263f32':'#536244';c.lineWidth=2;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+dx,y-12,x+dx+4,y-19);c.stroke();}}
if(n===6){for(let i=0;i<6;i++){let x=i*95,y=530+(i%2)*45;for(let j=0;j<5;j++){c.strokeStyle='#625e5744';c.lineWidth=1;c.beginPath();c.moveTo(x,y+65+j*20);c.lineTo(x+85,y+65+j*20);c.stroke();}}}
if(n===4||n===5){for(let i=0;i<4;i++){let y=570+i*45;ellipse(c,270+Math.sin(t*.2+i)*55,y,270,12,'#d4e0d018');}}
}
if(night&&n<8){c.fillStyle='#17264055';""")
# Grounded contact shadows for the cast and a mild cinematic vignette.
s=s.replace("c.translate(405-q*25,790);if(profiles[a])", "c.translate(405-q*25,790);E(c,0,0,profiles[a]?43:68,9,'#161b2344');if(profiles[a])")
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.11','v0.12')
s=s.replace('<label>Kamera <select id="cinema">','<label>Karakter yönü <select id="castFacing"><option>Ön</option><option>Sol yan</option><option>Sağ yan</option><option>Arka</option></select></label><label>Mimik <select id="castExpression"><option>Nötr</option><option>Mutlu</option><option>Öfkeli</option><option>Üzgün</option><option>Şaşkın</option></select></label><label><input type="checkbox" id="castTalk"> Konuşma önizlemesi</label><label>Kamera <select id="cinema">')
s=s.replace('<option>Otomatik</option></select></label><label>Hareket','<option>Otomatik</option><option>Sol kadraj</option><option>Sağ kadraj</option><option>Yüz yakın</option></select></label><label>Hareket')
s+="""<script>
(function(){
const previous=window.destanShot;
const colors={Aru:['#53766e','#392c26'],Alçin:['#864d48','#302723'],Temür:['#75634c','#8b8172'],Kargın:['#73604b','#49372b'],Tulu:['#586a78','#a59b89'],Barskan:['#763f39','#292522'],Koray:['#a1804e','#49392d'],Bögü:['#555b75','#b3aaa0'],Kutalmış:['#665078','#302a2b'],'Ayaz Karahan':['#394d60','#22262d']};
function oval(c,x,y,rx,ry,f){c.fillStyle=f;c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.fill();}
function path(c,d,f){const p=new Path2D(d);c.fillStyle=f;c.strokeStyle='#302923';c.lineWidth=2.5;c.fill(p);c.stroke(p);}
function draw(c,t,n,dir,face,talk,move){const [cloth,hair]=colors[n],back=dir==='Arka',side=dir.includes('yan'),walk=move==='Yürü',attack=move==='Saldır'||move==='Düello';
c.save();if(dir==='Sol yan')c.scale(-1,1);if(move==='Düş')c.rotate(1.48);c.translate(0,walk?-Math.abs(Math.sin(t*5))*5:0);
oval(c,0,0,35,7,'#22222244');
for(const i of [-1,1]){c.save();c.translate(i*(side?7:13),-53);c.rotate(walk?i*Math.sin(t*5)*.5:0);path(c,'M-9 0H9L12 44H-12Z','#51443a');path(c,'M-12 40H12L19 52H-14Z','#352b27');c.restore();}
path(c,side?'M-15 -116Q0 -126 15 -116L24 -48H-23Z':'M-25 -116Q0 -130 25 -116L34 -48Q0 -36 -34 -48Z',cloth);
if(back){path(c,'M-19 -116Q0 -103 19 -116L28 -53Q0 -41 -28 -53Z','#493c35');}else{c.strokeStyle='#d3af72';c.lineWidth=3;c.beginPath();c.moveTo(-15,-116);c.lineTo(0,-92);c.lineTo(15,-116);c.moveTo(0,-92);c.lineTo(0,-48);c.stroke();}
for(const i of [-1,1]){if(side&&i===-1)continue;c.save();c.translate(i*(side?8:23),-108);c.rotate(i*(.2+(attack?Math.max(0,Math.sin(t*5))*1.2:walk?Math.sin(t*5)*.4:0)));path(c,'M-8 0H8L10 23H-10Z',cloth);c.translate(0,23);c.rotate(.25);path(c,'M-8 0H8L9 21H-9Z',cloth);oval(c,0,23,6,7,'#d9ae87');c.restore();}
oval(c,0,-145,side?23:30,32,'#e2b68e');
if(back){oval(c,0,-151,31,32,hair);c.restore();return;}
path(c,side?'M-23 -145Q-32 -181 4 -180Q24 -177 22 -154L5 -166 -9 -146Z':'M-30 -143Q-38 -185 0 -180Q35 -182 30 -143L17 -162 0 -155 -16 -165Z',hair);
if(side)path(c,'M19 -149L29 -139 19 -136Z','#e2b68e');
for(const i of side?[1]:[-1,1]){let x=i*11;oval(c,x,-145,8,Math.sin(t*1.7)>.995?1:9,'#fff');oval(c,x+2,-145,4,5,'#302923');c.strokeStyle=hair;c.lineWidth=3;c.beginPath();c.moveTo(x-7,-157+(face==='Üzgün'?i*3:0));c.lineTo(x+7,-157+(face==='Öfkeli'?-i*5:0));c.stroke();}
const mx=side?14:0,open=talk?2+Math.abs(Math.sin(t*13))*5:face==='Şaşkın'?6:0;
if(open)oval(c,mx,-127,6,open,'#703c38');else{c.strokeStyle='#70463a';c.lineWidth=2;c.beginPath();c.moveTo(mx-7,-127);c.quadraticCurveTo(mx,-127+(face==='Mutlu'?6:face==='Üzgün'?-6:0),mx+7,-127);c.stroke();}
c.restore();}
window.destanShot=function(c,t,hero){const n=document.getElementById('castChoice').value,dir=document.getElementById('castFacing').value,face=document.getElementById('castExpression').value,talk=document.getElementById('castTalk').checked,cam=document.getElementById('cinema').value,move=document.getElementById('castMove').value;
c.save();if(['Sol kadraj','Sağ kadraj','Yüz yakın'].includes(cam)){const x=cam==='Sol kadraj'?160:405,y=cam==='Yüz yakın'?635:690,z=cam==='Yüz yakın'?1.7:1.25;c.translate(270,690);c.scale(z,z);c.translate(-x,-y);}
if(colors[n]&&(dir!=='Ön'||face!=='Nötr'||talk)){hero();c.save();c.translate(405,790);draw(c,t,n,dir,face,talk,move);c.restore();}else previous(c,t,hero);c.restore();};
})();
</script>"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.12','v0.13')
s=s.replace('<label>Karakter yönü', '<label>Aran yönü <select id="heroFacing"><option>Ön</option><option>Sol yan</option><option>Sağ yan</option><option>Arka</option></select></label><label>Konuşma sesi <input type="file" id="speechFile" accept="audio/*"></label><button id="speechPlay" type="button">Sesi oynat / durdur</button><label>Konuşan <select id="speaker"><option>Aran</option><option>Diğer karakter</option></select></label><label>Karakter yönü')
s=s.replace("const colors={Aru:", "const colors={Aran:['#53736c','#49342a'],Aru:")
# Use real decoded audio amplitude instead of a synthetic mouth cycle when playing.
s=s.replace("open=talk?2+Math.abs(Math.sin(t*13))*5:", "open=talk?(window.destanSpeechActive?window.destanMouth*8:2+Math.abs(Math.sin(t*13))*5):")
s=s.replace("if(open)oval(c,mx,-127,6,open", "if(open>.5)oval(c,mx,-127,6,open")
needle="if(colors[n]&&(dir!=='Ön'||face!=='Nötr'||talk)){hero();"
assert needle in s
s=s.replace(needle,"""const hf=document.getElementById('heroFacing').value,sp=document.getElementById('speaker').value;
const originalHero=hero;hero=()=>{if(hf==='Ön'&&!(window.destanSpeechActive&&sp==='Aran'))originalHero();else{c.save();c.translate(155,790);draw(c,t,'Aran',hf,face,window.destanSpeechActive&&sp==='Aran',move);c.restore();}};
if(colors[n]&&(dir!=='Ön'||face!=='Nötr'||talk||(window.destanSpeechActive&&sp==='Diğer karakter'))){hero();""")
s=s.replace("draw(c,t,n,dir,face,talk,move);","draw(c,t,n,dir,face,talk||(window.destanSpeechActive&&sp==='Diğer karakter'),move);")
s+="""<script>
(function(){
const input=document.getElementById('speechFile'),btn=document.getElementById('speechPlay'),audio=new Audio();let ctx,analyser,source,url,buffer;
window.destanSpeechActive=false;window.destanMouth=0;
input.addEventListener('change',()=>{audio.pause();if(url)URL.revokeObjectURL(url);if(input.files[0]){url=URL.createObjectURL(input.files[0]);audio.src=url;}});
btn.addEventListener('click',async()=>{if(!audio.src)return;if(!audio.paused){audio.pause();return;}try{if(!ctx){ctx=new (window.AudioContext||window.webkitAudioContext)();analyser=ctx.createAnalyser();analyser.fftSize=512;source=ctx.createMediaElementSource(audio);source.connect(analyser);analyser.connect(ctx.destination);buffer=new Float32Array(analyser.fftSize);}await ctx.resume();await audio.play();}catch(e){btn.textContent='Ses oynatılamadı';}});
function tick(){window.destanSpeechActive=!audio.paused&&!audio.ended;if(window.destanSpeechActive&&analyser){analyser.getFloatTimeDomainData(buffer);let sum=0;for(const v of buffer)sum+=v*v;let target=Math.min(1,Math.max(0,(Math.sqrt(sum/buffer.length)-.015)*8));window.destanMouth=.55*window.destanMouth+.45*target;}else window.destanMouth=0;requestAnimationFrame(tick);}tick();
})();
</script>"""
# Distinct breathing and attack anticipation in existing creature rigs.
s=s.replace("c.rotate(attack*.12-recoil*.1);","c.rotate(attack*.12-recoil*.1);c.scale(1+Math.sin(t*2)*.015,1+Math.sin(t*2)*.025);")
s=s.replace("const pulse=Math.max(0,Math.sin(t*4));","const pulse=Math.pow(Math.max(0,Math.sin(t*4)),2);c.translate(0,-Math.sin(t*2)*3);")
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.13','v0.14')
s+="""<script>
(function(){
const panel=document.createElement('section');panel.style.cssText='padding:12px;border:1px solid #777;border-radius:12px;margin:12px 0';
panel.innerHTML='<h3>Otomatik sahne yönetmeni</h3><p>MEKÂN: H1 Aşağı Oba / IŞIK: Gece / Aran: replik / KARAKTER: Tulu</p><textarea id="directorText" rows="8" style="width:100%" placeholder="Senaryoyu buraya yapıştır"></textarea><div><button id="directorBuild">Sahneleri hazırla</button> <button id="directorPlay">Oynat</button> <button id="directorStop">Durdur</button></div><pre id="directorStatus" style="white-space:pre-wrap"></pre><div id="directorCaption" style="font-weight:bold"></div>';
document.getElementById('artGallery').after(panel);
const $=id=>document.getElementById(id),status=$('directorStatus');let queue=[],index=0,token=0,timer;
function choose(id,value){const el=$(id);if(!el)return false;const opt=Array.from(el.options).find(o=>o.value.toLocaleLowerCase('tr')===value.toLocaleLowerCase('tr'));if(!opt)return false;el.value=opt.value;el.dispatchEvent(new Event('change'));return true;}
function compile(){let state={world:'Mevcut',light:'Gündüz',cast:'',camera:'Otomatik',face:'Nötr',move:''},out=[],errors=[];for(const [i,raw] of $('directorText').value.split(/\\r?\\n/).entries()){const line=raw.trim();if(!line)continue;const m=line.match(/^([^:]+):\\s*(.+)$/);if(!m){errors.push('Satır '+(i+1)+': başlık eksik');continue;}const k=m[1].trim().toLocaleUpperCase('tr'),v=m[2].trim();const map={'MEKÂN':'world','MEKAN':'world','IŞIK':'light','KARAKTER':'cast','KAMERA':'camera','MİMİK':'face','HAREKET':'move'};if(map[k]){state[map[k]]=v;continue;}const name=m[1].trim();if(!['ARAN','ANLATICI','SES'].includes(k)&&!Array.from($('castChoice').options).some(o=>o.value.toLocaleLowerCase('tr')===name.toLocaleLowerCase('tr'))){errors.push('Satır '+(i+1)+': bilinmeyen konuşmacı '+name);continue;}out.push({...state,name,text:v,seconds:Math.max(2,v.split(/\\s+/).length/2.3)});}queue=errors.length?[]:out;index=0;status.textContent=errors.length?errors.join('\\n'):queue.length+' replik hazır';return queue.length;}
function stop(){token++;clearTimeout(timer);if(window.speechSynthesis)window.speechSynthesis.cancel();$('castTalk').checked=false;$('directorCaption').textContent='';}
function next(run){if(run!==token)return;if(index>=queue.length){stop();status.textContent='Önizleme tamamlandı';return;}const q=queue[index++],k=q.name.toLocaleUpperCase('tr'),hero=k==='ARAN',narrator=k==='ANLATICI'||k==='SES';choose('worldArt',q.world);choose('worldLight',q.light);if(q.cast)choose('castChoice',q.cast);if(!hero&&!narrator)choose('castChoice',q.name);choose('speaker',hero?'Aran':'Diğer karakter');choose('castExpression',q.face);if(q.move)choose('castMove',q.move);choose('cinema',q.camera==='Otomatik'?(narrator?'Genel':hero?'Sol kadraj':'Sağ kadraj'):q.camera);$('castTalk').checked=!hero&&!narrator;$('directorCaption').textContent=q.name+': '+q.text;status.textContent=index+' / '+queue.length;
let done=false;function advance(){if(done||run!==token)return;done=true;clearTimeout(timer);next(run);}
if(window.speechSynthesis&&window.SpeechSynthesisUtterance){const u=new SpeechSynthesisUtterance(q.text);u.lang='tr-TR';u.onend=advance;u.onerror=()=>{if(run===token)timer=setTimeout(advance,q.seconds*1000);};window.speechSynthesis.speak(u);timer=setTimeout(()=>{if(run===token){done=true;window.speechSynthesis.cancel();next(run);}},Math.max(15000,q.seconds*3000));}else timer=setTimeout(advance,q.seconds*1000);}
$('directorBuild').onclick=()=>{stop();compile();};$('directorPlay').onclick=()=>{stop();if(compile())next(token);};$('directorStop').onclick=()=>{stop();status.textContent='Durduruldu';};
})();
</script>"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.14','v0.15')
s=s.replace("let queue=[],index=0,token=0,timer;", "let queue=[],index=0,token=0,timer;window.destanTimeline=null;")
s=s.replace("if(map[k]){state[map[k]]=v;continue;}", """if(map[k]){state[map[k]]=v;continue;}if(['GİRİŞ','ÇIKIŞ','BEKLE','YÜRÜ','SAVAŞ'].includes(k)){const seconds=Number(v);if(!Number.isFinite(seconds)||seconds<=0||seconds>120){errors.push('Satır '+(i+1)+': süre 0–120 saniye olmalı');continue;}out.push({...state,action:k,seconds,name:'',text:''});continue;}""")
s=s.replace("queue=errors.length?[]:out;index=0;", """let elapsed=0;for(const q of out){q.start=elapsed;elapsed+=q.seconds;q.end=elapsed;}queue=errors.length?[]:out;index=0;const list=$('directorTimeline');if(list)list.textContent=queue.map(q=>q.start.toFixed(1)+'–'+q.end.toFixed(1)+' sn | '+(q.action||q.name)+' '+q.text).join('\\\\n');""")
s=s.replace("function stop(){token++;", "function stop(){window.destanTimeline=null;token++;")
s=s.replace("const q=queue[index++],k=q.name", """const q=queue[index++];window.destanTimeline={action:q.action||'DİYALOG',start:performance.now(),duration:q.seconds*1000};if(q.action){choose('worldArt',q.world);choose('worldLight',q.light);if(q.cast)choose('castChoice',q.cast);choose('cinema',q.camera);if(q.action==='SAVAŞ')choose('castMove','Düello');else if(['GİRİŞ','ÇIKIŞ','YÜRÜ'].includes(q.action)){const opts=Array.from($('castMove').options);const walk=opts.find(o=>/yürü/i.test(o.value));if(walk)choose('castMove',walk.value);}else{const idle=Array.from($('castMove').options).find(o=>/bekle|duruş|sabit/i.test(o.value));if(idle)choose('castMove',idle.value);}$('castTalk').checked=false;$('directorCaption').textContent='';status.textContent=index+' / '+queue.length+' — '+q.action;timer=setTimeout(()=>next(run),q.seconds*1000);return;}const k=q.name""")
s=s.replace("document.getElementById('artGallery').after(panel);", """document.getElementById('artGallery').after(panel);const timeline=document.createElement('pre');timeline.id='directorTimeline';timeline.style.cssText='white-space:pre-wrap;max-height:240px;overflow:auto;font-size:12px';panel.append(timeline);""")
s+="""<script>
(function(){
const prior=window.destanShot;let zoom=1,pan=0,last=performance.now();
window.destanShot=function(c,t,hero){const q=window.destanTimeline,now=performance.now(),dt=Math.min(.1,(now-last)/1000);last=now;let target=1,targetPan=0;if(q){const p=Math.max(0,Math.min(1,(now-q.start)/q.duration));const ease=p*p*(3-2*p);if(q.action==='GİRİŞ')targetPan= -160*(1-ease);if(q.action==='ÇIKIŞ')targetPan=160*ease;if(q.action==='YÜRÜ')targetPan=-60+120*ease;if(q.action==='SAVAŞ')target=1.08+Math.sin(p*Math.PI)*.08;if(q.action==='DİYALOG')target=1.04;}zoom+=(target-zoom)*Math.min(1,dt*5);pan+=(targetPan-pan)*Math.min(1,dt*7);c.save();c.translate(270+pan,690);c.scale(zoom,zoom);c.translate(-270,-690);prior(c,t,hero);c.restore();};
})();
</script>"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

# Consolidated multi-actor preview; preserve legacy mode.
s=p.read_text().replace('v0.15','v0.16')
needle="window.destanShot=function(c,t,hero){const n=document.getElementById('castChoice').value"
assert needle in s
s=s.replace(needle,"window.destanDrawHuman=draw;window.destanHumanNames=Object.keys(colors);"+needle,1)
s+="""
<script>
(function(){
const panel=document.createElement('section');panel.innerHTML='<h3>Çoklu karakter sahnesi</h3><label><input type="checkbox" id="multiEnabled"> Çoklu sahne etkin</label><textarea id="multiData" rows="6" style="width:100%" placeholder="Aran;150;790;Ön;Yürü;Nötr"></textarea><button id="multiApply">Sahneyi uygula</button><button id="multiSave">Kaydet</button><button id="multiLoad">Yükle</button><label>Kamera takibi <select id="multiFollow"><option>Genel</option></select></label><p id="multiStatus"></p>';
document.getElementById('artGallery').after(panel);
const $=id=>document.getElementById(id);let actors=[],cx=270,cy=690,z=1;
function parse(text){const result=[],names=new Set();for(const [i,line] of text.split(/\\r?\\n/).entries()){if(!line.trim())continue;const [name,x,y,dir='Ön',move='Bekle',face='Nötr']=line.split(';').map(v=>v.trim());if(!window.destanHumanNames.includes(name)||names.has(name)||!x||!y||!Number.isFinite(+x)||!Number.isFinite(+y)||+x<0||+x>540||+y<200||+y>960||!['Ön','Sol yan','Sağ yan','Arka'].includes(dir)||!['Bekle','Yürü','Saldır','Düş'].includes(move)||!['Nötr','Mutlu','Öfkeli','Üzgün','Şaşkın'].includes(face))throw Error('Geçersiz karakter veya konum: satır '+(i+1));names.add(name);result.push({name,x:+x,y:+y,dir,move,face});}if(!result.length||result.length>12)throw Error('1–12 karakter gerekli');return result;}
function apply(){try{const next=parse($('multiData').value);actors=next;const sel=$('multiFollow');sel.replaceChildren(new Option('Genel','Genel'),...actors.map(a=>new Option(a.name,a.name)));$('multiStatus').textContent=actors.length+' karakter hazır';return true;}catch(e){$('multiStatus').textContent=e.message;return false;}}
$('multiApply').onclick=apply;
$('multiSave').onclick=()=>{if(apply())try{localStorage.setItem('destan.multi.v1',$('multiData').value);$('multiStatus').textContent='Sahne kaydedildi';}catch(e){$('multiStatus').textContent='Kayıt başarısız';}};
$('multiLoad').onclick=()=>{try{const v=localStorage.getItem('destan.multi.v1');if(v===null)throw Error('Kayıt yok');$('multiData').value=v;apply();}catch(e){$('multiStatus').textContent=e.message;}};
const previous=window.destanShot;window.destanShot=function(c,t,hero){if(!$('multiEnabled').checked||!actors.length)return previous(c,t,hero);const target=actors.find(a=>a.name===$('multiFollow').value);cx+=((target?target.x:270)-cx)*.08;cy+=((target?target.y-95:690)-cy)*.08;z+=((target?1.45:1)-z)*.08;c.save();c.translate(270,690);c.scale(z,z);c.translate(-cx,-cy);for(const a of [...actors].sort((a,b)=>a.y-b.y)){c.save();c.translate(a.x+(a.move==='Yürü'?Math.sin(t*.7)*24:0),a.y);c.scale(a.y/790,a.y/790);window.destanDrawHuman(c,t,a.name,a.dir,a.face,false,a.move);c.restore();}c.restore();};
})();
</script>
"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

# v0.17: visual differentiation, provisional art profiles, independent motion.
s=p.read_text().replace('v0.16','v0.17')
needle="function draw(c,t,n,dir,face,talk,move){const [cloth,hair]=colors[n]"
assert needle in s
s=s.replace(needle,"""const artProfiles={Aran:[1,1,0,0],Aru:[.91,.96,1,0],Alçin:[.94,1.02,2,0],Temür:[1.12,1.06,0,2],Kargın:[1.16,1.03,2,1],Tulu:[.91,.94,0,2],Barskan:[1.19,1.08,1,1],Koray:[1.03,.97,2,1],Bögü:[.94,1.01,0,2],Kutalmış:[1.08,1,1,1],'Ayaz Karahan':[1.2,1.1,2,1]};
function draw(c,t,n,dir,face,talk,move){const profile=artProfiles[n]||[1,1,0,0];const [cloth,hair]=colors[n]""",1)
needle="c.save();if(dir==='Sol yan')c.scale(-1,1);"
assert needle in s
s=s.replace(needle,"c.save();c.scale(profile[0],profile[1]);if(dir==='Sol yan')c.scale(-1,1);",1)
needle="oval(c,0,-145,side?23:30,32,'#e2b68e');"
assert needle in s
s=s.replace(needle,"""oval(c,0,-145,side?23:30,32,'#e2b68e');
if(!back){oval(c,-(side?18:29),-143,5,8,'#c99b76');if(!side)oval(c,29,-143,5,8,'#c99b76');if(profile[3])path(c,profile[3]===2?'M-24 -134Q0 -115 24 -134L17 -108Q0 -94 -17 -108Z':'M-23 -132Q0 -116 23 -132L15 -117Q0 -110 -15 -117Z',hair);if(profile[2]===1)path(c,'M-28 -161Q-40 -142 -28 -121L-21 -150Z',hair);if(profile[2]===2)path(c,'M-25 -169Q0 -190 27 -166L18 -160 -8 -172Z',hair);}
""",1)
needle="for(const i of [-1,1]){if(side&&i===-1)continue;"
assert needle in s
s=s.replace(needle,"""if(profile[0]>1.1){path(c,'M-29 -113L-14 -120 -9 -102 -31 -97Z','#72675a');path(c,'M29 -113L14 -120 9 -102 31 -97Z','#72675a');}
path(c,'M-29 -62H29V-54H-29Z','#46352b');path(c,'M-5 -63H5V-53H-5Z','#c5a36a');
for(const i of [-1,1]){if(side&&i===-1)continue;""",1)
s=s.replace("c.translate(a.x+(a.move==='Yürü'?Math.sin(t*.7)*24:0),a.y);","c.translate(a.x+(a.move==='Yürü'?Math.sin(t*.7)*24:0)+(a.move==='Saldır'?Math.pow(Math.max(0,Math.sin(t*5)),2)*16:0),a.y);")
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.17','v0.20')
needle="function monster(c,n,t){const [body,glow,k]=monsters[n];"
assert needle in s
s=s.replace(needle,"""function monster(c,n,t){const [body,glow,k]=monsters[n];
if(k===0||k===4||k===5){c.save();const phase=Math.max(0,Math.sin(t*4));E(c,0,0,65,10,'#22222255');
for(const i of [-1,1]){c.save();c.translate(i*27,-70);c.rotate(i*phase*.12);P(c,'M-19 0H19L26 62H-26Z',body);P(c,'M-26 50H26V66H-26Z','#34343a');c.restore();}
P(c,k===5?'M-35 -160L0 -190 35 -160 62 -45 0 -65 -62 -45Z':'M-55 -155L0 -180 55 -155 45 -65 -45 -65Z',body);
for(const i of [-1,1]){c.save();c.translate(i*45,-140);c.rotate(i*(.25+phase*.85));P(c,'M-22 0H22L17 48H-17Z',body);c.translate(0,45);c.rotate(i*phase*.4);P(c,k===4?'M-18 0H18L30 65 0 50 -30 65Z':'M-16 0H16L24 44H-24Z',body);c.restore();}
P(c,k===0?'M-38 -175L-55 -235 -12 -205 0 -245 12 -205 55 -235 38 -175 0 -150Z':k===4?'M-40 -175L-30 -240 0 -215 30 -240 40 -175 0 -145Z':'M-35 -175L-70 -220 -22 -205 0 -235 22 -205 70 -220 35 -175 0 -145Z',body);
for(const i of [-1,1])E(c,i*15,-179,8,4,glow);
for(let j=0;j<4;j++){const y=-145+j*20;P(c,'M-22 '+y+'l22 9 22 -9 -22 18Z',glow,body,2);}
c.restore();return;}
""",1)
needle="if(night&&n<8){c.fillStyle='#17264055';"
assert needle in s
s=s.replace(needle,"""if(n===1||n===6){for(let i=0;i<7;i++){let x=18+i*81,y=745+(i%3)*12;poly(c,'M'+x+' '+y+'h42v7h-42Z','#68513d');poly(c,'M'+x+' '+(y-24)+'h5v38h-5Z','#594637');}}
if(n===2){for(let i=0;i<20;i++){let x=(i*113)%540,y=720+(i*67)%230;poly(c,'M'+x+' '+y+'l12 -9 19 8 -12 7Z','#534941');}}
if(n===4||n===5){for(let i=0;i<6;i++){let x=i*98-20;poly(c,'M'+x+' 960l14 -95 8 95Z','#263f35');}}
if(night&&n<8){c.fillStyle='#17264055';""",1)
s+="""
<script>
(function(){
const panel=document.createElement('section');panel.innerHTML='<h3>Savaş animasyon testi</h3><button id="combatPreview">Saldırı ve darbe testi</button><button id="combatReset">Sıfırla</button><p id="combatState"></p>';document.getElementById('artGallery').after(panel);
let start=null;const $=id=>document.getElementById(id),prior=window.destanShot;
$('combatPreview').onclick=()=>{start=performance.now();$('castMove').value='Düello';$('castMove').dispatchEvent(new Event('change'));};
$('combatReset').onclick=()=>{start=null;$('combatState').textContent='';};
window.destanShot=function(c,t,hero){if(start===null)return prior(c,t,hero);const elapsed=(performance.now()-start)/1000;const stages=['Hazırlık','Saldırı','İsabet','Darbe tepkisi','Toparlanma'];const bounds=[.7,1.3,1.5,2.2,3];let i=bounds.findIndex(v=>elapsed<v);if(i<0){start=null;$('combatState').textContent='Test tamamlandı';return prior(c,t,hero);}$('combatState').textContent=stages[i];const phase=[.1,.65,.85,1.15,1.8][i];prior(c,phase,hero);if(i===2){c.save();c.strokeStyle='#ffdb91';c.lineWidth=4;for(let j=0;j<8;j++){let a=j*Math.PI/4;c.beginPath();c.moveTo(320,680);c.lineTo(320+Math.cos(a)*35,680+Math.sin(a)*35);c.stroke();}c.restore();}};
})();
</script>
"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

# v0.25: director validation, speech acting and local audio mixer.
s=p.read_text().replace('v0.20','v0.25')
needle="if(map[k]){state[map[k]]=v;continue;}"
assert needle in s
s=s.replace(needle,"""if(map[k]){const ids={world:'worldArt',light:'worldLight',cast:'castChoice',camera:'cinema',face:'castExpression',move:'castMove'};const el=$(ids[map[k]]);if(!el||!Array.from(el.options).some(o=>o.value.toLocaleLowerCase('tr')===v.toLocaleLowerCase('tr'))){errors.push('Satır '+(i+1)+': geçersiz '+k+' — '+v);continue;}state[map[k]]=v;continue;}""",1)
needle="function stop(){window.destanTimeline=null;token++;"
assert needle in s
s=s.replace(needle,"function stop(){window.destanSpeaking=null;window.destanTimeline=null;token++;",1)
needle="const k=q.name.toLocaleUpperCase('tr'),hero=k==='ARAN',narrator=k==='ANLATICI'||k==='SES';"
assert needle in s
s=s.replace(needle,needle+"window.destanSpeaking=narrator?null:q.name;",1)
needle="window.destanDrawHuman(c,t,a.name,a.dir,a.face,false,a.move);"
assert needle in s
s=s.replace(needle,"window.destanDrawHuman(c,t,a.name,a.dir,a.face,window.destanSpeaking===a.name,a.move);",1)
s+="""
<script>
(function(){
const panel=document.createElement('section');panel.innerHTML='<h3>Ses ve müzik mikseri</h3><label>Müzik <input id="mixMusic" type="file" accept="audio/*"></label><label>Ses düzeyi <input id="mixMusicVol" type="range" min="0" max="100" value="30"></label><label><input id="mixLoop" type="checkbox" checked> Döngü</label><button id="mixPlay">Müziği başlat</button><button id="mixStop">Durdur</button><label>Efekt <input id="mixEffect" type="file" accept="audio/*"></label><label>Efekt düzeyi <input id="mixEffectVol" type="range" min="0" max="100" value="70"></label><button id="mixFxPlay">Efekti oynat</button><label>Türkçe cihaz sesi <select id="mixVoice"><option value="">Varsayılan</option></select></label><label>Konuşma hızı <input id="mixRate" type="range" min="70" max="130" value="100"></label><p id="mixStatus"></p>';document.getElementById('artGallery').after(panel);
const $=id=>document.getElementById(id),music=new Audio(),fx=new Audio();let urls={};
function load(input,a,key){const f=$(input).files[0];if(!f)return;a.pause();if(urls[key])URL.revokeObjectURL(urls[key]);urls[key]=URL.createObjectURL(f);a.src=urls[key];$('mixStatus').textContent=f.name+' hazır';}
$('mixMusic').onchange=()=>load('mixMusic',music,'music');$('mixEffect').onchange=()=>load('mixEffect',fx,'fx');
function play(a){if(!a.src){$('mixStatus').textContent='Önce ses dosyası seçin';return;}a.play().catch(e=>$('mixStatus').textContent='Oynatma hatası: '+e.message);}
$('mixMusicVol').oninput=()=>music.volume=+$('mixMusicVol').value/100;$('mixEffectVol').oninput=()=>fx.volume=+$('mixEffectVol').value/100;$('mixLoop').onchange=()=>music.loop=$('mixLoop').checked;
music.volume=.3;fx.volume=.7;music.loop=true;
$('mixPlay').onclick=()=>play(music);$('mixStop').onclick=()=>{music.pause();music.currentTime=0;fx.pause();};$('mixFxPlay').onclick=()=>{fx.currentTime=0;play(fx);};
function voices(){if(!window.speechSynthesis)return;const sel=$('mixVoice'),old=sel.value;sel.replaceChildren(new Option('Varsayılan',''),...speechSynthesis.getVoices().filter(v=>v.lang.toLowerCase().startsWith('tr')).map(v=>new Option(v.name,v.voiceURI)));sel.value=old;}
if(window.speechSynthesis){voices();speechSynthesis.addEventListener('voiceschanged',voices);}
window.destanConfigureVoice=function(u){u.rate=+$('mixRate').value/100;const v=window.speechSynthesis.getVoices().find(v=>v.voiceURI===$('mixVoice').value);if(v)u.voice=v;};
document.addEventListener('visibilitychange',()=>{if(document.hidden){music.pause();fx.pause();}});
})();
</script>
"""
needle="u.lang='tr-TR';u.onend=advance;"
assert needle in s
s=s.replace(needle,"u.lang='tr-TR';if(window.destanConfigureVoice)window.destanConfigureVoice(u);u.onend=advance;",1)
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

# Project persistence and capability-tested video preview recording.
s=p.read_text().replace('v0.25','v0.29')
s+="""
<script>
(function(){
const panel=document.createElement('section');panel.innerHTML='<h3>Proje yönetimi ve video</h3><input id="projectName" placeholder="Proje adı"><button id="projectSave">Kaydet</button><select id="projectList"></select><button id="projectLoad">Aç</button><button id="projectExport">JSON dışa aktar</button><label>JSON içe aktar <input id="projectImport" type="file" accept=".json,application/json"></label><button id="recordStart">Video önizleme kaydı</button><button id="recordStop">Kaydı bitir</button><p id="projectStatus"></p><a id="recordDownload" hidden>Video dosyası</a>';document.getElementById('artGallery').after(panel);
const $=id=>document.getElementById(id),key='destan.projects.v1',fields=['directorText','multiData','multiEnabled','worldArt','worldLight','castChoice','castMove','castFacing','castExpression','heroFacing','cinema','mixMusicVol','mixEffectVol','mixRate','mixLoop'];let recorder=null,url=null;
function report(t){$('projectStatus').textContent=t;}
function read(){return JSON.parse(localStorage.getItem(key)||'{}');}
function snapshot(){const values={};for(const id of fields){const el=$(id);if(el)values[id]=el.type==='checkbox'?el.checked:el.value;}return {schema:1,name:$('projectName').value.trim(),values};}
function validate(p){if(!p||p.schema!==1||typeof p.name!=='string'||!p.name.trim()||p.name.length>120||!p.values||typeof p.values!=='object')throw Error('Geçersiz proje');for(const id of fields){const el=$(id),v=p.values[id];if(v===undefined||!el)continue;if(el.type==='checkbox'?typeof v!=='boolean':typeof v!=='string')throw Error('Geçersiz alan: '+id);if(el.tagName==='SELECT'&&!Array.from(el.options).some(o=>o.value===v))throw Error('Bilinmeyen seçenek: '+id);}}
function restore(p){validate(p);$('projectName').value=p.name;for(const id of fields){const el=$(id),v=p.values[id];if(!el||v===undefined)continue;if(el.type==='checkbox')el.checked=v;else el.value=v;el.dispatchEvent(new Event('change'));el.dispatchEvent(new Event('input'));}if($('multiData').value.trim())$('multiApply').click();report('Proje açıldı; yerel ses dosyalarını yeniden seçin.');}
function refresh(){const sel=$('projectList');sel.replaceChildren(...Object.keys(read()).map(n=>new Option(n,n)));}
function safe(fn){return async()=>{try{await fn();}catch(e){report(e.message);}};}
$('projectSave').onclick=safe(()=>{const p=snapshot();validate(p);const all=read();Object.defineProperty(all,p.name,{value:p,enumerable:true,configurable:true,writable:true});localStorage.setItem(key,JSON.stringify(all));refresh();report('Proje kaydedildi');});
$('projectLoad').onclick=safe(()=>restore(read()[$('projectList').value]));
$('projectExport').onclick=safe(()=>{const p=snapshot();validate(p);const u=URL.createObjectURL(new Blob([JSON.stringify(p,null,2)],{type:'application/json'}));const a=document.createElement('a');a.href=u;a.download='turk-destani-proje.json';a.click();setTimeout(()=>URL.revokeObjectURL(u),30000);});
$('projectImport').onchange=safe(async()=>{const f=$('projectImport').files[0];if(!f)return;if(f.size>2000000)throw Error('Proje dosyası çok büyük');restore(JSON.parse(await f.text()));});
$('recordStart').onclick=safe(()=>{if(recorder&&recorder.state!=='inactive')throw Error('Kayıt zaten sürüyor');const canvas=Array.from(document.querySelectorAll('canvas')).sort((a,b)=>b.width*b.height-a.width*a.height)[0];if(!canvas||!canvas.captureStream||!window.MediaRecorder)throw Error('Bu cihaz video kaydını desteklemiyor');const mime=['video/mp4','video/webm;codecs=vp8','video/webm'].find(m=>MediaRecorder.isTypeSupported(m));if(!mime)throw Error('Desteklenen video biçimi yok');const stream=canvas.captureStream(30),chunks=[];recorder=new MediaRecorder(stream,{mimeType:mime,videoBitsPerSecond:5000000});recorder.ondataavailable=e=>{if(e.data.size)chunks.push(e.data);};recorder.onstop=()=>{stream.getTracks().forEach(t=>t.stop());if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(new Blob(chunks,{type:mime}));const a=$('recordDownload');a.href=url;a.download='turk-destani.'+(mime.includes('mp4')?'mp4':'webm');a.hidden=false;report('Sessiz önizleme hazır: '+mime);};recorder.onerror=e=>report('Kayıt hatası');recorder.start(1000);report(canvas.width+'×'+canvas.height+' / hedef 30 FPS / sessiz kayıt');});
$('recordStop').onclick=()=>{if(recorder&&recorder.state==='recording')recorder.stop();};
document.addEventListener('visibilitychange',()=>{if(document.hidden&&recorder&&recorder.state==='recording')recorder.stop();});
try{refresh();}catch(e){report(e.message);}
})();
</script>
"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

# v0.30: approved episode outline, not invented dialogue.
s=p.read_text().replace('v0.29','v0.30')
s+="""
<script>
(function(){
const episodes=[
['Küller İçinde','Baskın; Tamga; Eşik ve Ses. Tamga basan kişinin kimliği açıklanmaz.'],
['Aile Yadigârları','Aran yeniden uyanır; annesinin bileziği ve izler.'],
['Kül Yutan Kargan','Şirdakbek; Kargın ve Tulu; Kargan öncesi Küller Yeniden Tütüyor; Kargan karşılaşması.'],
['Kül Vadisi','Aru; bölgesel bozulma; kafile güzergâhı.'],
['Çorak Alaz Muhafızı','Kül sırtındaki karşılaşma.'],
['İftira','Yoltaş; Alçin; karakol kayıtları.'],
['Bir Babanın Ardından','Babanın ölümünün kayıtlardan doğrulanması; Kırık Taşın Gözü.'],
['Hain','Barskan pususu; Koray bağlantısı.'],
['Yelbegenin Gölgesi','Orman kalbindeki karşılaşma.'],
['Annenin Hatırası','Temür, annenin ölümüne ilişkin şahsi tanıklığını aktarır.'],
['Köklerarası Bekçi','Koruluk koruyucusuyla karşılaşma.'],
['Kutluşehir’in Sırrı','Taş Arşivi; Bögü; Kutalmış; emanet.'],
['Ayaz Karahan','Ayaz ile yüzleşme.'],
['Kapının Ardındaki Varlık','Sargun kimliğinin açığa çıkması.'],
['Son Sipahi','Kara Yankı, Zirve Yarması, Sargun sırasıyla; Sargun öldürülmez, kapının ardına itilir; canlı bağ.']];
const panel=document.createElement('section');panel.innerHTML='<h3>15 bölümlük hikâye planı</h3><select id="canonEpisode"></select><p id="canonOutline"></p><p>Onaylı olay iskeleti; tamamlanmış senaryo değildir.</p><button id="episodeDraftSave">Bölüm senaryosunu kaydet</button><button id="episodeDraftLoad">Bölüm senaryosunu aç</button><p id="episodeDraftStatus"></p>';document.getElementById('artGallery').after(panel);
const $=id=>document.getElementById(id),sel=$('canonEpisode');sel.replaceChildren(...episodes.map((e,i)=>new Option((i+1)+'. '+e[0],String(i))));
function show(){$('canonOutline').textContent=episodes[Number(sel.value)][1];}
sel.onchange=show;show();
$('episodeDraftSave').onclick=()=>{try{localStorage.setItem('destan.episode.draft.'+sel.value,$('directorText').value);$('episodeDraftStatus').textContent='Taslak kaydedildi';}catch(e){$('episodeDraftStatus').textContent=e.message;}};
$('episodeDraftLoad').onclick=()=>{try{const v=localStorage.getItem('destan.episode.draft.'+sel.value);if(v===null){$('episodeDraftStatus').textContent='Bu bölümün senaryosu henüz yok';return;}if($('directorText').value.trim()&&!confirm('Mevcut düzenleyici metni değiştirilsin mi?'))return;$('directorText').value=v;$('episodeDraftStatus').textContent='Taslak açıldı';}catch(e){$('episodeDraftStatus').textContent=e.message;}};
})();
</script>
"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

# v0.31: editorial timing diagnostics; no fabricated story text.
s=p.read_text().replace('v0.30','v0.31')
needle="let elapsed=0;for(const q of out){q.start=elapsed;elapsed+=q.seconds;q.end=elapsed;}"
assert needle in s
s=s.replace(needle,needle+"window.destanCompiled=errors.length?null:{duration:elapsed,lines:out.map(q=>({...q}))};",1)
s+="""
<script>
(function(){
const panel=document.createElement('section');panel.innerHTML='<h3>Bölüm tempo kontrolü</h3><p>Hedef: 120 saniye. Açılışta olay, kısa doğal replikler, sürekli ilerleme ve güçlü kapanış.</p><button id="paceCheck">Senaryoyu denetle</button><pre id="paceReport" style="white-space:pre-wrap"></pre>';document.getElementById('artGallery').after(panel);
document.getElementById('paceCheck').onclick=()=>{document.getElementById('directorBuild').click();const p=window.destanCompiled,r=document.getElementById('paceReport');if(!p||!p.lines.length){r.textContent='Önce geçerli senaryo girin.';return;}const speech=p.lines.filter(q=>!q.action),actions=p.lines.filter(q=>q.action),words=speech.reduce((a,q)=>a+q.text.trim().split(/\\s+/).length,0);const notes=['Tahmini süre: '+p.duration.toFixed(1)+' sn (gerçek ses süresi değildir)','Kelime: '+words,'Replik: '+speech.length+' / Hareket komutu: '+actions.length];if(p.duration>125)notes.push('Süre hedefi aşılıyor.');if(p.duration<110)notes.push('Hedefin altında; olay yoğunluğunu kontrol edin.');for(const q of p.lines)if(q.seconds>12&&!q.action)notes.push('Uzun replik: '+q.name+' — '+q.seconds.toFixed(1)+' sn');if(!actions.length)notes.push('Hareket komutu bulunamadı.');notes.push('Açılış, olay ilerlemesi, kanon ve kapanış insan değerlendirmesi gerektirir.');r.textContent=notes.join('\\n');};
})();
</script>
"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

# Integrate imported audio with canvas recording where Web Audio is supported.
s=p.read_text().replace('v0.31','v0.32')
needle="const $=id=>document.getElementById(id),music=new Audio(),fx=new Audio();let urls={};"
assert needle in s
s=s.replace(needle,needle+"""
let audioContext=null,mixDestination=null;
window.destanAudioStream=async function(){if(!audioContext){const C=window.AudioContext||window.webkitAudioContext;if(!C)throw Error('Web Audio desteklenmiyor');audioContext=new C();mixDestination=audioContext.createMediaStreamDestination();for(const a of [music,fx]){const source=audioContext.createMediaElementSource(a);source.connect(audioContext.destination);source.connect(mixDestination);}}await audioContext.resume();return mixDestination.stream;};
""",1)
needle="const stream=canvas.captureStream(30),chunks=[];"
assert needle in s
s=s.replace(needle,"""const stream=canvas.captureStream(30),chunks=[];if($('recordAudio').checked){try{const audio=await window.destanAudioStream();for(const track of audio.getAudioTracks())stream.addTrack(track.clone());}catch(e){stream.getTracks().forEach(t=>t.stop());throw e;}}""",1)
needle="$('recordStart').onclick=safe(()=>{"
assert needle in s
s=s.replace(needle,"$('recordStart').onclick=safe(async()=>{",1)
needle='<button id="recordStart">Video önizleme kaydı</button>'
assert needle in s
s=s.replace(needle,'<label><input type="checkbox" id="recordAudio" checked> Müzik ve efektleri kayda al</label>'+needle,1)
s=s.replace("report('Sessiz önizleme hazır: '+mime);","report('Önizleme hazır: '+mime);",1)
s=s.replace("+' / hedef 30 FPS / sessiz kayıt'","+' / hedef 30 FPS / '+($('recordAudio').checked?'müzik ve efekt':'sessiz kayıt')",1)
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.32','v0.33')
needle="const input=document.getElementById('speechFile'),btn=document.getElementById('speechPlay'),audio=new Audio();let ctx,analyser,source,url,buffer;"
assert needle in s
s=s.replace(needle,needle+"""
let speechDestination;
async function prepareSpeech(){if(!ctx){ctx=new (window.AudioContext||window.webkitAudioContext)();analyser=ctx.createAnalyser();analyser.fftSize=512;source=ctx.createMediaElementSource(audio);source.connect(analyser);analyser.connect(ctx.destination);speechDestination=ctx.createMediaStreamDestination();analyser.connect(speechDestination);buffer=new Float32Array(analyser.fftSize);}await ctx.resume();}
window.destanSpeechStream=async()=>{await prepareSpeech();return speechDestination.stream;};
""",1)
needle="if(!ctx){ctx=new (window.AudioContext||window.webkitAudioContext)();analyser=ctx.createAnalyser();analyser.fftSize=512;source=ctx.createMediaElementSource(audio);source.connect(analyser);analyser.connect(ctx.destination);buffer=new Float32Array(analyser.fftSize);}await ctx.resume();await audio.play();"
assert needle in s
s=s.replace(needle,"await prepareSpeech();await audio.play();",1)
needle="for(const track of audio.getAudioTracks())stream.addTrack(track.clone());"
assert needle in s
s=s.replace(needle,"""const speech=await window.destanSpeechStream();const C=window.AudioContext||window.webkitAudioContext;const merge=new C();const destination=merge.createMediaStreamDestination();for(const input of [audio,speech])merge.createMediaStreamSource(input).connect(destination);await merge.resume();for(const track of destination.stream.getAudioTracks())stream.addTrack(track.clone());stream.destanMerge=merge;""",1)
s=s.replace("stream.getTracks().forEach(t=>t.stop());if(url)","stream.getTracks().forEach(t=>t.stop());if(stream.destanMerge)stream.destanMerge.close();if(url)",1)
s=s.replace("Müzik ve efektleri kayda al","Yüklenen konuşma, müzik ve efektleri kayda al",1)
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.33','v0.34')
s+="""
<script>
(function(){
const pilot="MEKÂN: H1 Aşağı Oba\\nIŞIK: Gece\\nANLATICI: Aşağı Oba alevler içindeydi. Aran'ın bildiği dünya, gözlerinin önünde yok oluyordu.\\nAran: Ana! Baba! Neredesiniz?\\nYÜRÜ: 5\\nANLATICI: Aran ailesini aradı. Fakat baskının ortasında hayatta kalmak bile giderek imkânsızlaşıyordu.\\nAran: Hayır! Burada olmalılar!\\nANLATICI: Aldığı yaralar onu yere serdi. O anda kimliğini bilmediği biri, bedenine Tamga'yı bastı.\\nBEKLE: 5\\nANLATICI: Aran'ın gözleri kapandı. Alevlerin uğultusu kesildi. Fakat ölüm, onun için son değildi.\\nMEKÂN: Mevcut\\nANLATICI: Kendini yaşayanların dünyasına benzemeyen bir yerde, Eşik'te buldu.\\nAran: Ben neredeyim?\\nBEKLE: 3\\nSes: Ölümlü, burada işin yok.\\nAran: Sen kimsin?\\nSes: Yaşayanların yoluna dön.\\nANLATICI: Aran cevap bekledi. Fakat karşısındaki Ses, kimliğini açıklamadı. Eşik onu kabul etmiyordu.\\nAran: Ailem... Onlara ne oldu?\\nBEKLE: 4\\nANLATICI: Soruları cevapsız kaldı. Geri dönmekten başka yolu yoktu. Tamga'nın anlamını da başına gelenlerin sebebini de henüz bilmiyordu.\\nÇIKIŞ: 5\\nANLATICI: Şimdi onu bekleyen şey, ardında bıraktığı obanın külleri ve ailesinin akıbetine dair bilinmezlikti.";
const select=document.getElementById('canonEpisode'),button=document.createElement('button'),status=document.createElement('p');button.textContent='Hazır pilot senaryosunu aç';select.after(button,status);
function refresh(){button.disabled=select.value!=='0';status.textContent=button.disabled?'Bu bölümün hazır senaryosu henüz tamamlanmadı.':'Pilot uyarlama taslağı hazır; ses ve görsel prova bekliyor.';}
select.addEventListener('change',refresh);refresh();
button.onclick=()=>{const editor=document.getElementById('directorText');if(editor.value.trim()&&!confirm('Düzenleyicideki metin değiştirilsin mi?'))return;editor.value=pilot;document.getElementById('directorBuild').click();};
})();
</script>
"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)

s=p.read_text().replace('v0.34','v0.35')
s+="""
<script>
(function(){
const drafts=["MEKÂN: H1 Aşağı Oba\\nANLATICI: Aran gözlerini yeniden açtığında baskının geride bıraktığı yıkımla karşı karşıyaydı. Eşik'ten dönmüştü ama ailesi ortada yoktu.\\nAran: Ana! Baba!\\nYÜRÜ: 6\\nANLATICI: Cevap gelmedi. Aran yıkıntıları araştırmaya başladı. Her iz, ailesine ulaşmak için yeni bir umut demekti.\\nBEKLE: 4\\nANLATICI: Annesinin bileziğiyle karşılaşınca durdu. Ailesinden kalan bu hatıra, araştırmasının yönünü değiştirecekti.\\nAran: Annemin bileziği... Burada ne işi var?\\nANLATICI: Bilezikle bağlantılı görüntü ve çevredeki fiziksel izler, Kül Vadisi yönünü işaret ediyordu. Ancak Aran'ın önünde henüz aşması gereken engeller vardı.\\nYÜRÜ: 8\\nAran: Sizi bulmadan durmayacağım.\\nANLATICI: Aran artık yalnızca baskından kurtulan bir adam değildi. Ailesinin başına ne geldiğini öğrenmek için yola çıkmıştı. Fakat obanın çevresindeki tehlike henüz sona ermemişti.\\nBEKLE: 5\\nANLATICI: Kargan'a ulaşmak için önce bölgedeki tehditle yüzleşmesi gerekecekti.","MEKÂN: H1 Aşağı Oba\\nKARAKTER: Tulu\\nANLATICI: Aran'ın ailesini arayışı, onu Şirdakbek yoluna çıkardı. Kargın ve Tulu ile karşılaşması, bölgedeki tehdidin sürdüğünü ortaya koydu.\\nAran: Baskının ardından hâlâ tehlike var mı?\\nTulu: Çevreyi araştırmalısın.\\nYÜRÜ: 5\\nANLATICI: Aran, kül izcileri, kara tırnaklar ve kül çağıranlarla karşılaştı. Bölgeyi temizlemek için peş peşe mücadele etti.\\nSAVAŞ: 10\\nANLATICI: Araştırmasının ardından Tulu'ya döndü. İri ayak izleri ve Kargan'ın gözcüleri, asıl tehdide giden yolu belirginleştiriyordu.\\nKARAKTER: Kül Yutan Kargan\\nYÜRÜ: 5\\nANLATICI: Nihayet Kül Yutan Kargan karşısındaydı. Aran'ın yoluna devam edebilmesi için bu engeli aşması gerekiyordu.\\nAran: Yolumu kesemeyeceksin.\\nSAVAŞ: 12\\nANLATICI: Kargan yenildi. Aran'ın önündeki yol açılmıştı. Ancak ailesine ilişkin cevaplar hâlâ uzaktaydı.\\nÇIKIŞ: 5\\nANLATICI: Bir sonraki durağı Kül Vadisi'ydi.","MEKÂN: H2 Kül Vadisi\\nANLATICI: Aran Kül Vadisi'ne ulaştığında ailesinin izlerini takip etmeyi sürdürdü. Burada karşılaştığı bozulma, araştırmasını daha da karmaşık hâle getirdi.\\nKARAKTER: Aru\\nAran: Burada neler oluyor?\\nAru: Bölgedeki bozulmayı araştırıyorum.\\nANLATICI: Aru'nun araştırmasıyla Aran'ın izlediği kaçak kafile güzergâhı örtüşüyordu.\\nAran: O hâlde aynı yolu araştırmalıyız.\\nYÜRÜ: 8\\nANLATICI: Aran iki ayrı araştırmanın bulgularını birleştirdi. Kafile güzergâhını takip ettikçe yolun üzerindeki tehlikeler de arttı.\\nBEKLE: 4\\nANLATICI: Kül sırtına ulaştıklarında yollarını bölgesel bozulmadan etkilenmiş bir muhafız kesti.\\nKARAKTER: Çorak Alaz Muhafızı\\nAran: Geçmemiz gerekiyor.\\nANLATICI: Fakat muhafızın bulunduğu geçidi aşmak kolay olmayacaktı.\\nBEKLE: 5"],select=document.getElementById('canonEpisode'),button=document.createElement('button'),status=document.createElement('p');button.textContent='Hazır bölüm taslağını aç';select.after(button,status);
function refresh(){const i=Number(select.value);button.disabled=i<1||i>3;status.textContent=button.disabled?'':'Uyarlama taslağı; süre ve görsel prova bekliyor.';}
select.addEventListener('change',refresh);refresh();
button.onclick=()=>{const editor=document.getElementById('directorText');if(editor.value.trim()&&!confirm('Düzenleyicideki metin değiştirilsin mi?'))return;editor.value=drafts[Number(select.value)-1];document.getElementById('directorBuild').click();};
})();
</script>
"""
p.write_text(s)
for js in re.findall(r'<script>(.*?)</script>',s,re.S):
    with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as tmp:
        tmp.write(js);tmp.flush();subprocess.run(['node','--check',tmp.name],check=True)
