// Rodar: node --test scripts/testes.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { proximaPeca, travadas } from './proxima.mjs';
import { conferir } from '../cloudflare/disparador.mjs';

const t = (h) => `2026-12-25T${h}:00-03:00`;
const agora = new Date(t('13:00'));
const agenda = [{ id: 'b', quando: t('12:30') }, { id: 'a', quando: t('12:00') }, { id: 'futura', quando: t('18:30') }];

test('pega a mais antiga vencida e ignora a futura', () => {
  assert.equal(proximaPeca(agenda, {}, agora).id, 'a');
  assert.equal(proximaPeca(agenda, { a: { ok: true }, b: { ok: true } }, agora), null);
  assert.equal(proximaPeca(agenda, { a: { ok: true }, b: { ok: true } }, new Date(t('18:30'))).id, 'futura');
});
test('peça com erro espera 1 hora e não trava a fila', () => {
  const erro = (h) => ({ a: { ok: false, tentativa: new Date(t(h)).toISOString() } });
  assert.equal(proximaPeca(agenda, erro('12:30'), agora).id, 'b');
  assert.equal(proximaPeca(agenda, { ...erro('12:30'), b: { ok: true } }, agora), null);
  assert.equal(proximaPeca(agenda, { ...erro('12:00'), b: { ok: true } }, agora).id, 'a');
  assert.equal(proximaPeca(agenda, erro('11:00'), agora).id, 'b');
});
test('peça reservada sem resultado nunca volta sozinha', () => {
  const e = { a: { emAndamento: true, tentativa: '2026-12-01T00:00:00Z' }, b: { ok: true } };
  assert.equal(proximaPeca(agenda, e, agora), null);
  assert.deepEqual(travadas(agenda, e), ['a']);
});

// GitHub de mentira para o disparador
const github = ({ estado = {}, runs = [], quebra = 0 }) => {
  const disparos = [];
  const buscar = async (url, o) => {
    assert.match(o.headers.Authorization, /^Bearer chave$/);
    if (quebra) return new Response('{}', { status: quebra });
    if (url.includes('/contents/agenda.json')) return Response.json(agenda);
    if (url.includes('/contents/publicados.json')) return Response.json(estado);
    if (url.includes('/runs?')) return Response.json({ workflow_runs: runs });
    if (url.endsWith('/dispatches')) { disparos.push(JSON.parse(o.body)); return new Response(null, { status: 204 }); }
    throw new Error('endereço inesperado: ' + url);
  };
  return { buscar, disparos };
};
const env = { GITHUB_TOKEN: 'chave\n' };

test('disparador aciona o robô quando há peça vencida', async () => {
  const g = github({ runs: [{ status: 'completed', conclusion: 'success', updated_at: t('12:00') }] });
  assert.match(await conferir(env, agora, g.buscar), /^a: robô acionado/);
  assert.deepEqual(g.disparos, [{ ref: 'main', inputs: { acao: 'publicar-proxima' } }]);
});
test('disparador fica quieto: sem chave, sem peça, robô rodando ou falha recente', async () => {
  const quieto = async (o, e = env) => { const g = github(o); const r = await conferir(e, agora, g.buscar); assert.equal(g.disparos.length, 0); return r; };
  assert.match(await quieto({}, {}), /GITHUB_TOKEN/);
  assert.match(await quieto({ estado: { a: { ok: true }, b: { ok: true } } }), /Nada vencido/);
  assert.match(await quieto({ runs: [{ status: 'queued' }] }), /já está rodando/);
  assert.match(await quieto({ runs: [{ status: 'completed', conclusion: 'failure', updated_at: t('12:30') }] }), /espero 1 hora/);
});
test('depois de 1 hora da falha, tenta de novo; chave recusada vira erro visível', async () => {
  const g = github({ runs: [{ status: 'completed', conclusion: 'failure', updated_at: t('11:30') }] });
  assert.match(await conferir(env, agora, g.buscar), /robô acionado/);
  await assert.rejects(conferir(env, agora, github({ quebra: 401 }).buscar), /respondeu 401/);
});
