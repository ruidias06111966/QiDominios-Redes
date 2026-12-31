const fs=require('fs'),{chromium}=require('playwright'),{spawn}=require('child_process');
const b=f=>fs.readFileSync(f).toString('base64');
const W=1080;
// cada padrão recebe p (0..1) = quanto já foi "montado", e z (0..1) = destaque da falha
const cl=(x)=>Math.max(0,Math.min(1,x));
const pad={
 licencas(p,z){const m=[31,28,31,30,31,30,31,31,30,31,30,31];let o='',n=0;const cw=952/31;
  m.forEach((d,r)=>{for(let c=0;c<d;c++){n++;const alvo=r===7&&c===18;const v=cl(p*1.15*365/40-n/40+0);if(v<=0)continue;
   const x=64+c*cw,y=r*57;o+=alvo?`<rect x="${x-z*9}" y="${y-z*9}" width="${20+z*18}" height="${44+z*18}" rx="${10+z*5}" fill="#FFD21F"/>`:`<rect x="${x}" y="${y}" width="20" height="44" rx="10" fill="#8FC3A5" opacity="${v}"/>`}});return [o,12*57-13]},
 padaria(p,z){let o='';const cw=952/8,rh=134;for(let i=0;i<40;i++){if(i/40>p)continue;const c=i%8,r=(i/8)|0,x=64+c*cw+cw/2,y=r*rh+60;
   if(i===28){o+=`<ellipse cx="${x}" cy="${y}" rx="44" ry="56" fill="none" stroke="#5A2A0C" stroke-width="5" stroke-dasharray="11 9"/>`;continue}
   o+=`<ellipse cx="${x}" cy="${y}" rx="46" ry="58" fill="#A6501A"/><path d="M${x-21} ${y-8}l34 -24M${x-13} ${y+30}l34 -24" stroke="#FFE2A6" stroke-width="9" fill="none" stroke-linecap="round"/>`}return [o,5*134-18]},
 chaves(p,z){let o='';const cw=952/9;for(let i=0;i<27;i++){if(i/27>p)continue;const c=i%9,r=(i/9)|0,x=64+c*cw+cw/2,y=r*224,f=i===14?'#F0442E':'#14284F',t=(i*7)%4;
   const d=[[118,142,166],[124,150,168],[116,138,160],[128,146,170]][t];
   o+=`<g fill="${f}"><path fill-rule="evenodd" d="M${x} ${y}a38 38 0 1 0 .1 0zM${x} ${y+14}a13 13 0 1 1 -.1 0z"/><rect x="${x-10}" y="${y+66}" width="20" height="130"/>${d.map((q,k)=>`<rect x="${x+8}" y="${y+q}" width="${[22,14,20][(k+t)%3]}" height="13"/>`).join('')}</g>`}return [o,3*224-28]},
 barbeiros(p,z){let o='<defs><pattern id="s" width="150" height="150" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)"><rect width="150" height="150" fill="#fff"/><rect width="150" height="50" fill="#D7263D"/><rect y="75" width="150" height="50" fill="#1B3FA0"/></pattern></defs>';
   const h=[400,560,320,610,470],w=952/5;h.forEach((a,i)=>{const H=Math.max(0,a*cl(p*2-i*.2)),x=64+i*w+18,y=660-H;if(H<30)return;
   o+=`<rect x="${x}" y="${y}" width="${w-36}" height="${H}" fill="url(#s)"/><rect x="${x-12}" y="${y-22}" width="${w-12}" height="24" rx="6" fill="#2A1020"/><rect x="${x-12}" y="648" width="${w-12}" height="24" rx="6" fill="#2A1020"/>`});return [o,672]},
 obras(p,z){let o='';const rh=66,cw=952/6;let k=0;for(let r=9;r>=0;r--){const im=r%2;for(let c=0;c<(im?7:6);c++){k++;const x=64+(im?c-.5:c)*cw,x0=Math.max(64,x)+4,x1=Math.min(1016,x+cw)-4,feito=r>=4;
   if(feito&&k/39>p*1.02)continue;o+=feito?`<rect x="${x0}" y="${r*rh}" width="${x1-x0}" height="${rh-8}" fill="#B8371F"/>`:`<rect x="${x0+2}" y="${r*rh+2}" width="${x1-x0-4}" height="${rh-12}" fill="none" stroke="#7E98A6" stroke-width="4" stroke-dasharray="12 9"/>`}}return [o,652]},
 mensalidades(p,z){let o='';const cw=952/8,rh=112;for(let i=0;i<48;i++){if(i/48>p)continue;const c=i%8,r=(i/8)|0,x=64+c*cw+7,y=r*rh,f=[12,29,38].includes(i);
   const w=cw-14;let e='';for(let q=0;q<7;q++)e+=`l${w/14} 8l${w/14} -8`;
   o+=f?`<path d="M${x} ${y}h${w}v86${e.replace(/l(\S+) /g,'l-$1 ')}z" fill="#FF8A3D"/>`:`<path d="M${x} ${y}h${w}v86${e.replace(/l(\S+) /g,'l-$1 ')}z" fill="#F3E9FF"/><path d="M${x+w/2-22} ${y+44}l15 16l30 -34" stroke="#4B1D7A" stroke-width="11" fill="none"/>`}return [o,658]},
};
const P=[
 ['licencas','#0C5C3F','#fff','Em um destes 365 dias a sua licença vence.','O QiLicenciamento avisa antes, com tempo de renovar.','demo-licenciamento'],
 ['padaria','#F6B52E','#3A1A06','Saíram 40 pães. O caixa registrou 39.','O QiPadarias mostra a diferença ao fechar o caixa.','demo-padarias'],
 ['chaves','#BFE0F5','#14284F','27 serviços feitos. Um ainda não foi pago.','O QiKey Pro controla do atendimento ao recebimento.','demo-chaveiros'],
 ['barbeiros','#F7B7BE','#2A1020','Cinco barbeiros. Cinco comissões diferentes.','O QiBarbeiros calcula a de cada um na hora da venda.','demo-barbeiros'],
 ['obras','#DCE7EC','#142B36','A obra está em 60%. E o dinheiro?','O QiObras mostra o orçado e o gasto em cada fase.','demo-obras'],
 ['mensalidades','#4B1D7A','#fff','48 clientes. Três não pagaram este mês. Quais?','O QiGestão mostra quem atrasou e manda o lembrete.','demo-assinaturas'],
];
const css=`@font-face{font-family:B;src:url(data:font/ttf;base64,${b('BigShoulders-Bold.ttf')})}@font-face{font-family:I;src:url(data:font/ttf;base64,${b('InstrumentSans-Regular.ttf')})}@font-face{font-family:I;font-weight:700;src:url(data:font/ttf;base64,${b('InstrumentSans-Bold.ttf')})}*{margin:0;box-sizing:border-box}body{width:1080px;overflow:hidden;position:relative;font-family:I}h1{font:122px/.95 B;letter-spacing:-.01em;position:absolute;left:64px;right:50px;text-wrap:balance}svg{position:absolute;left:0}.r{position:absolute;left:64px;right:64px;font-size:35px;line-height:1.25;font-weight:700}.p{position:absolute;left:0;right:0;bottom:0;background:#0A0F1E;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:0 64px}.p img{height:54px}.p div{font-size:27px;text-align:right;line-height:1.35}`;
const LOGO='data:image/png;base64,'+b('logo.png');
function html([k,bg,fg,h,r,d],H,p=1,z=1,o={h:1,r:1}){const v=H===1920,[g,ph]=pad[k](p,z);const th=v?230:46,ty=v?700:H-128-64-46-ph-0,f=v?250:128;
 const py=v?640:H-f-ph-(24+42+34);
 return `<style>${css}body{height:${H}px;background:${bg};color:${fg}}</style><h1 style="top:${th}px;opacity:${o.h}">${h}</h1><svg width="1080" height="${ph+4}" style="top:${py}px;overflow:visible">${g}</svg><div class="r" style="top:${py+ph+24}px;opacity:${o.r}">${r}</div><div class="p" style="height:${f}px;${v?'align-items:flex-start;padding-top:44px':''}"><img src="${LOGO}"><div><b>Teste grátis: ${d}.qidominios.com.br</b><br>WhatsApp (61) 98275-0884</div></div>`}
(async()=>{const br=await chromium.launch(),pg=await br.newPage({viewport:{width:W,height:1350}});
 if(process.argv[2]!=='video'){for(const x of P){await pg.setContent(html(x,1350));await pg.evaluate(()=>document.fonts.ready);
  const m=await pg.evaluate(()=>{const a=document.querySelector('h1').getBoundingClientRect(),s=document.querySelector('svg').getBoundingClientRect(),r=document.querySelector('.r').getBoundingClientRect(),q=document.querySelector('.p').getBoundingClientRect();return `titulo→arte ${Math.round(s.top-a.bottom)} | resposta→rodapé ${Math.round(q.top-r.bottom)}`});
  await pg.screenshot({path:x[0]+'.png'});console.log(x[0],m)}}
 else{const x=P.find(q=>q[0]===process.argv[3]),fps=30,T=11;await pg.setViewportSize({width:1080,height:1920});
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-i','-','-i','som.wav','-t',T,'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',`${x[0]}.mp4`]);
  let ult='',buf;for(let i=0;i<fps*T;i++){const t=i/fps,p=cl(t/4.2),z=t<5?0:cl((t-5)/.35)*(1+.25*Math.sin(Math.min(t-5,1.2)*10)*Math.exp(-(t-5)*3)),h=html(x,1920,p,z,{h:cl(t/.3),r:cl((t-6)/.4)});
   if(h!==ult){await pg.setContent(h);if(!i)await pg.evaluate(()=>document.fonts.ready);buf=await pg.screenshot({type:'jpeg',quality:94});ult=h}
   if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await new Promise(r=>ff.on('close',r))}
 await br.close()})();
