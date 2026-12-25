// Escolhe a próxima peça a publicar. Usado pelo robô (scripts/publicar.mjs) e pelo disparador (cloudflare/disparador.mjs).
export const ESPERA_ERRO_MS = 60 * 60 * 1000; // depois de um erro, a mesma peça só volta a ser tentada em 1 hora

export function proximaPeca(agenda, estado, agora = new Date()) {
  const vencidas = agenda.filter((x) => {
    if (new Date(x.quando) > agora) return false;
    const r = estado[x.id];
    if (!r) return true;
    // emAndamento sem resultado: a execução caiu no meio. Pode já ter saído, então só volta à mão (publicar-peca).
    if (r.ok || r.emAndamento) return false;
    return agora - new Date(r.tentativa) >= ESPERA_ERRO_MS;
  });
  // Peça nova passa na frente de peça com erro, para uma falha não travar a fila; depois, a mais antiga.
  const comErro = (x) => (estado[x.id] ? 1 : 0);
  return vencidas.sort((a, b) => comErro(a) - comErro(b) || new Date(a.quando) - new Date(b.quando))[0] || null;
}

export const travadas = (agenda, estado) => agenda.filter((x) => estado[x.id]?.emAndamento).map((x) => x.id);
