// Disparador da agenda (Cloudflare Workers, plano gratuito): a cada 5 minutos vê se há peça vencida e aciona o robô
// do GitHub (publicar.yml), porque o agendamento do próprio GitHub atrasa horas. Não publica nada por conta própria.
// Segredo: GITHUB_TOKEN (chave do GitHub só deste repositório, com permissão "Actions: Read and write").
import { proximaPeca, ESPERA_ERRO_MS } from '../scripts/proxima.mjs';

const REPO = 'https://api.github.com/repos/ruidias06111966/QiDominios-Redes';

export async function conferir(env, agora = new Date(), buscar = (...a) => fetch(...a)) {
  if (!env.GITHUB_TOKEN) return 'Falta o segredo GITHUB_TOKEN.';
  const gh = async (caminho, opcoes = {}) => {
    const r = await buscar(REPO + caminho, {
      ...opcoes,
      headers: {
        Authorization: `Bearer ${env.GITHUB_TOKEN.trim()}`,
        Accept: caminho.startsWith('/contents/') ? 'application/vnd.github.raw+json' : 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28',
        'User-Agent': 'disparador-agenda',
      },
    });
    if (!r.ok) throw new Error(`GitHub respondeu ${r.status} em ${caminho.split('?')[0]}`);
    return r.status === 204 ? null : r.json().catch(() => null);
  };

  const [agenda, estado] = await Promise.all([gh('/contents/agenda.json?ref=main'), gh('/contents/publicados.json?ref=main')]);
  const peca = proximaPeca(agenda, estado, agora);
  if (!peca) return 'Nada vencido.';

  const { workflow_runs: execucoes } = await gh('/actions/workflows/publicar.yml/runs?per_page=5');
  if (execucoes.some((x) => x.status !== 'completed')) return `${peca.id}: o robô já está rodando.`;
  const ultima = execucoes[0];
  if (ultima?.conclusion === 'failure' && agora - new Date(ultima.updated_at) < ESPERA_ERRO_MS) {
    return `${peca.id}: a última execução falhou; espero 1 hora.`;
  }

  await gh('/actions/workflows/publicar.yml/dispatches', {
    method: 'POST',
    body: JSON.stringify({ ref: 'main', inputs: { acao: 'publicar-proxima' } }),
  });
  return `${peca.id}: robô acionado.`;
}

export default {
  async scheduled(evento, env) {
    console.log(await conferir(env));
  },
};
