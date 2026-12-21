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
