// Estilo Foto: posts 1080x1350 e vídeos 1080x1920. Uso: node gerar.cjs | node gerar.cjs video <id>
const fs=require('fs'),{chromium}=require('playwright'),{spawn}=require('child_process');const b=f=>fs.readFileSync(__dirname+'/'+f).toString('base64');
const ff=(n,f,w=400)=>`@font-face{font-family:${n};font-weight:${w};src:url(data:font/ttf;base64,${b(f)})}`;
const CSS=ff('G','Gloock-Regular.ttf')+ff('I','InstrumentSans-Regular.ttf')+ff('I','InstrumentSans-Bold.ttf',700)+`*{margin:0;box-sizing:border-box}body{width:1080px;position:relative;overflow:hidden;background:#0A0F1E;color:#fff;font-family:I}.f{position:absolute;left:0;right:0;top:0;overflow:hidden}.f div{position:absolute;inset:0;background-size:cover}.f:after{content:'';position:absolute;inset:0;background:linear-gradient(#0A0F1E00 42%,#0A0F1Ecc 84%,#0A0F1E)}h1{font:400 1px/1.06 G;position:absolute;left:72px;white-space:nowrap}h1 span{display:block}p{position:absolute;left:72px;right:72px;font-size:37px;line-height:1.35;color:#D5DEEA}.r{position:absolute;left:72px;right:72px;display:flex;justify-content:space-between;align-items:flex-end}.r img{height:62px}.r div{font-size:28px;line-height:1.4;text-align:right}`;
const P=[
 ['obras','controle-gestao-obras','55% 40%','Obra de dia.|Contas à noite.','O QiObras soma o gasto de cada fase por você.','demo-obras'],
 ['chaves','chaveiros-servicos-tecnicos','40% 50%','A chave tem lugar.|O serviço também.','No QiKey Pro, todo atendimento fica registrado.','demo-chaveiros'],
 ['contabil','contabilidade','62% 50%','Digitou no financeiro.|Digitou de novo.','No QiContábil, um lançamento serve para os dois.','demo-contabil'],
 ['licencas','licenciamento-alvaras','35% 40%','Assinar é rápido.|Lembrar do prazo, não.','O QiLicenciamento alerta antes de a licença vencer.','demo-licenciamento'],
 ['mensalidades','gestao-assinaturas','48% 50%','Quem já pagou|este mês?','O QiGestão Assinaturas mostra quem está em atraso.','demo-assinaturas'],
 ['clinicas','saude-clinicas','0% 50%','Atendeu hoje.|E a nota fiscal?','O QiControle NF-e mostra o que ainda falta emitir.','demo-controle-nfe'],
 ['comercio','controle-estoque','70% 50%','Quanto você ganha|em cada produto?','O QiComércio desconta o frete e a taxa do cartão.','demo-comercio'],
 ['sob-medida','pintores-prestadores','42% 50%','Feito sob medida.|Como o seu trabalho.','Sistemas a partir de R$ 49,90 por mês.',''],
];
const LOGO='data:image/png;base64,'+b('logo.png'),cl=x=>Math.max(0,Math.min(1,x)),ez=x=>1-Math.pow(1-cl(x),3);
function html([id,f,pos,t,r,d],H,s=99){const v=H===1920,fh=v?1240:920,top=v?1050:760,l=t.split('|'),m=Math.max(...l.map(x=>x.length)),fs=Math.min(112,Math.floor(936/(m*.525)));
 const y2=top+fs*1.06*2+44,o=a=>v?`opacity:${ez((s-a)/.7)}`:'';
 return `<style>${CSS}body{height:${H}px}</style><div class="f" style="height:${fh}px"><div style="background-image:url(data:image/webp;base64,${b(f+'.webp')});background-position:${pos};transform:scale(${v?(1+.09*Math.min(s,10)/10).toFixed(5):1})"></div></div><h1 style="font-size:${fs}px;top:${top}px">${l.map((x,i)=>`<span style="${o(.5+i*1.5)}">${x}</span>`).join('')}</h1><p style="top:${y2}px;${o(3.6)}">${r}</p><div class="r" style="${v?'top:1500px':'bottom:64px'};${o(4.8)}"><img src="${LOGO}"><div><b>${d?d+'.':''}qidominios.com.br</b><br>${d?'Teste grátis. ':''}WhatsApp (61) 98275-0884</div></div>`}
(async()=>{const br=await chromium.launch(),pg=await br.newPage({viewport:{width:1080,height:1350}});
 if(process.argv[2]!=='video')for(const x of P){await pg.setContent(html(x,1350));await pg.evaluate(()=>document.fonts.ready);
  const m=await pg.evaluate(()=>{const r=q=>document.querySelector(q).getBoundingClientRect(),h=r('h1'),p=r('p'),f=r('.r');return `largura do título ${Math.round(h.right)} | resposta→rodapé ${Math.round(f.top-p.bottom)}`});await pg.screenshot({path:x[0]+'.png'});console.log(x[0],m)}
 else{const x=P.find(q=>q[0]===process.argv[3]),T=10,fps=30;await pg.setViewportSize({width:1080,height:1920});const g=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-i','-','-i','piano.wav','-t',T,'-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',x[0]+'.mp4']);
  for(let i=0;i<T*fps;i++){await pg.setContent(html(x,1920,i/fps));if(!i){await pg.evaluate(()=>document.fonts.ready)}const u=await pg.screenshot({type:'jpeg',quality:93});if(!g.stdin.write(u))await new Promise(r=>g.stdin.once('drain',r))}
  g.stdin.end();await new Promise(r=>g.on('close',r))}
 await br.close()})();
