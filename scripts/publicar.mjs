// Publica no Instagram e na Página do Facebook a próxima peça vencida da agenda.
// Roda no GitHub Actions (Node 20+, sem dependências). Segredos: META_PAGE_TOKEN (chave da Página) e,
// para o Threads, THREADS_TOKEN (chave do Threads; sem ela, o Threads é pulado sem erro).
//
// Uso:
//   node scripts/publicar.mjs                 -> publica a peça mais antiga com data já vencida
//   node scripts/publicar.mjs --id <id>       -> publica essa peça agora (teste), mesmo fora da data
//   node scripts/publicar.mjs --testar        -> só confere a chave (nome da Página e do Instagram)
//   adicione --simular para não publicar nada (mostra o que faria)
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { proximaPeca, travadas } from './proxima.mjs';

const API = 'https://graph.facebook.com/v22.0';
const TOKEN = process.env.META_PAGE_TOKEN;
const THREADS_API = 'https://graph.threads.net/v1.0';
const THREADS_TOKEN = process.env.THREADS_TOKEN;
const BASE = (process.env.MIDIA_BASE || 'https://ruidias06111966.github.io/QiDominios-Redes/').replace(/\/?$/, '/');
const args = process.argv.slice(2);
const simular = args.includes('--simular');
const testar = args.includes('--testar');
const idForcado = args.includes('--id') ? args[args.indexOf('--id') + 1] : null;

const agenda = JSON.parse(readFileSync('agenda.json', 'utf8'));
const estado = existsSync('publicados.json') ? JSON.parse(readFileSync('publicados.json', 'utf8')) : {};
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

// Grava o registro e, no GitHub, já envia para a main. Chamado ANTES de publicar (reserva) e no fim:
// sem a reserva gravada, a peça não sai; assim um erro de gravação nunca faz a mesma peça sair duas vezes.
async function salvar(mensagem) {
  writeFileSync('publicados.json', JSON.stringify(estado, null, 2) + '\n');
  if (!process.env.GITHUB_ACTIONS) return;
  const git = (...a) => execFileSync('git', a, { stdio: 'pipe' });
  git('add', 'publicados.json');
  git('commit', '-m', mensagem);
  for (let i = 1; ; i++) {
    try {
      git('pull', '--rebase', 'origin', 'main');
      git('push', 'origin', 'HEAD:main');
      return;
    } catch (e) {
      try { git('rebase', '--abort'); } catch { /* não havia rebase em andamento */ }
      if (i === 5) throw new Error(`não consegui gravar o registro: ${e.stderr || e.message}`);
      await espera(3000 * i);
    }
  }
}
const url = (arq) => BASE + arq.split('/').map(encodeURIComponent).join('/');

async function meta(caminho, params = {}, metodo = 'POST') {
  const corpo = new URLSearchParams({ ...params, access_token: TOKEN });
  const r = metodo === 'GET'
    ? await fetch(`${API}/${caminho}?${corpo}`)
    : await fetch(`${API}/${caminho}`, { method: 'POST', body: corpo });
  const j = await r.json();
  if (j.error) throw new Error(`${caminho}: ${j.error.message} (código ${j.error.code}${j.error.error_subcode ? '/' + j.error.error_subcode : ''})`);
  return j;
}

// Espera o Instagram terminar de processar um vídeo ou carrossel (até ~6 min).
async function aguardarPronto(container) {
  for (let i = 0; i < 36; i++) {
    const { status_code, status } = await meta(container, { fields: 'status_code,status' }, 'GET');
    if (status_code === 'FINISHED') return;
    if (status_code === 'ERROR' || status_code === 'EXPIRED') throw new Error(`Instagram recusou a mídia: ${status}`);
    await espera(10000);
  }
  throw new Error('Instagram não terminou de processar a mídia a tempo.');
}

async function instagram(ig, p) {
  let container;
  if (p.tipo === 'reel') {
    ({ id: container } = await meta(`${ig}/media`, { media_type: 'REELS', video_url: url(p.arquivos[0]), caption: p.legenda, share_to_feed: 'true' }));
  } else if (p.tipo === 'story') {
    const k = p.arquivos[0].endsWith('.mp4') ? { video_url: url(p.arquivos[0]) } : { image_url: url(p.arquivos[0]) };
    ({ id: container } = await meta(`${ig}/media`, { media_type: 'STORIES', ...k }));
  } else if (p.tipo === 'carrossel') {
    const filhos = [];
    for (const a of p.arquivos) filhos.push((await meta(`${ig}/media`, { image_url: url(a), is_carousel_item: 'true' })).id);
    for (const f of filhos) await aguardarPronto(f);
    ({ id: container } = await meta(`${ig}/media`, { media_type: 'CAROUSEL', children: filhos.join(','), caption: p.legenda }));
  } else {
    ({ id: container } = await meta(`${ig}/media`, { image_url: url(p.arquivos[0]), caption: p.legenda }));
  }
  await aguardarPronto(container);
  const { id } = await meta(`${ig}/media_publish`, { creation_id: container });
  return id;
}

// Threads: texto de no máximo 500 caracteres (sem hashtags), com o link do site no fim.
function textoThreads(legenda) {
  const fim = '\n\nqidominios.com.br';
  const paragrafos = legenda.split(/\n\s*\n/).map((t) => t.trim()).filter((t) => t && !/^#/.test(t));
  let txt = '';
  for (const par of paragrafos) {
    if ((txt ? txt.length + 2 : 0) + par.length + fim.length > 500) break;
    txt = txt ? `${txt}\n\n${par}` : par;
  }
  if (!txt) txt = (paragrafos[0] || '').slice(0, 500 - fim.length - 1).trim();
  return txt.includes('qidominios.com.br') ? txt : txt + fim;
}

async function threadsApi(caminho, params = {}, metodo = 'POST') {
  const corpo = new URLSearchParams({ ...params, access_token: THREADS_TOKEN });
  const r = metodo === 'GET'
    ? await fetch(`${THREADS_API}/${caminho}?${corpo}`)
    : await fetch(`${THREADS_API}/${caminho}`, { method: 'POST', body: corpo });
  const j = await r.json();
  if (j.error) throw new Error(`threads ${caminho}: ${j.error.message} (código ${j.error.code})`);
  return j;
}

async function threadsPronto(container) {
  for (let i = 0; i < 36; i++) {
    const { status, error_message } = await threadsApi(container, { fields: 'status,error_message' }, 'GET');
    if (status === 'FINISHED') return;
    if (status === 'ERROR' || status === 'EXPIRED') throw new Error(`Threads recusou a mídia: ${error_message || status}`);
    await espera(10000);
  }
  throw new Error('Threads não terminou de processar a mídia a tempo.');
}

async function threads(p) {
  if (p.tipo === 'story') return null; // o Threads não tem stories
  const text = textoThreads(p.legenda);
  let container;
  if (p.tipo === 'reel') {
    ({ id: container } = await threadsApi('me/threads', { media_type: 'VIDEO', video_url: url(p.arquivos[0]), text }));
  } else if (p.tipo === 'carrossel') {
    const filhos = [];
    for (const a of p.arquivos) filhos.push((await threadsApi('me/threads', { media_type: 'IMAGE', image_url: url(a), is_carousel_item: 'true' })).id);
    for (const f of filhos) await threadsPronto(f);
    ({ id: container } = await threadsApi('me/threads', { media_type: 'CAROUSEL', children: filhos.join(','), text }));
  } else {
    ({ id: container } = await threadsApi('me/threads', { media_type: 'IMAGE', image_url: url(p.arquivos[0]), text }));
  }
  await threadsPronto(container);
  return (await threadsApi('me/threads_publish', { creation_id: container })).id;
}

async function facebook(pagina, p) {
  if (p.tipo === 'story') return null; // Stories só no Instagram.
  if (p.tipo === 'reel') return (await meta(`${pagina}/videos`, { file_url: url(p.arquivos[0]), description: p.legenda })).id;
  if (p.tipo === 'carrossel') {
    const fotos = [];
    for (const a of p.arquivos) fotos.push((await meta(`${pagina}/photos`, { url: url(a), published: 'false' })).id);
    const anexos = Object.fromEntries(fotos.map((id, i) => [`attached_media[${i}]`, JSON.stringify({ media_fbid: id })]));
    return (await meta(`${pagina}/feed`, { message: p.legenda, ...anexos })).id;
  }
  return (await meta(`${pagina}/photos`, { url: url(p.arquivos[0]), caption: p.legenda })).id;
}

async function main() {
  if (!TOKEN && !simular) throw new Error('Falta o segredo META_PAGE_TOKEN no repositório.');
  const pag = simular && !TOKEN ? { id: 'pagina', name: '(simulação)', instagram_business_account: { id: 'ig', username: 'simulacao' } }
    : await meta('me', { fields: 'id,name,instagram_business_account{id,username}' }, 'GET');
  const ig = pag.instagram_business_account?.id;
  console.log(`Página: ${pag.name} | Instagram: ${pag.instagram_business_account ? '@' + pag.instagram_business_account.username : 'NÃO LIGADO'}`);
  if (THREADS_TOKEN) {
    const t = await threadsApi('me', { fields: 'id,username' }, 'GET');
    console.log(`Threads: @${t.username}`);
  } else console.log('Threads: sem a chave THREADS_TOKEN (o Threads é pulado).');
  if (testar) return;

  const agora = new Date();
  const p = idForcado
    ? agenda.find((x) => x.id === idForcado)
    : proximaPeca(agenda, estado, agora);
  const presas = travadas(agenda, estado);
  if (presas.length) console.log(`ATENÇÃO: sem resultado gravado, conferir nas redes antes de publicar de novo: ${presas.join(', ')}`);
  if (!p) return console.log(idForcado ? `Peça "${idForcado}" não existe na agenda.` : 'Nada a publicar agora.');
  console.log(`Peça: ${p.id} (${p.tipo}) — ${p.arquivos.length} arquivo(s)`);
  if (simular) return console.log('Simulação: nada foi publicado.', p.arquivos.map(url), p.redes.includes('threads') ? `\nTexto do Threads (${textoThreads(p.legenda).length} caracteres):\n${textoThreads(p.legenda)}` : '');

  const reg = (estado[p.id] = { ...(estado[p.id] || {}), tentativa: agora.toISOString(), emAndamento: true });
  await salvar(`Reserva: ${p.id}`);
  const erros = [];
  for (const rede of p.redes) {
    if (reg[rede]) continue; // já saiu nessa rede numa tentativa anterior
    try {
      if (rede === 'instagram') {
        if (!ig) throw new Error('Instagram não está ligado à Página.');
        reg.instagram = await instagram(ig, p);
      } else if (rede === 'facebook') {
        reg.facebook = await facebook(pag.id, p);
      } else if (rede === 'threads') {
        if (!THREADS_TOKEN) { console.log('  threads: pulado (sem chave)'); continue; }
        reg.threads = await threads(p);
      }
      console.log(`  ${rede}: publicado`);
    } catch (e) {
      erros.push(`${rede}: ${e.message}`);
      console.log(`  ${rede}: ERRO — ${e.message}`);
    }
  }
  reg.ok = erros.length === 0;
  reg.erros = erros.length ? erros : undefined;
  delete reg.emAndamento;
  await salvar(`Registro de publicação: ${p.id}`);
  if (erros.length) process.exitCode = 1; // o GitHub avisa por e-mail quando a rotina falha
}

main().catch((e) => { console.error(e.message); process.exitCode = 1; });
