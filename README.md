# qidominios-redes

Publicação automática das peças da QiDomínios no **Instagram**, na **Página do Facebook** e no **Threads**, pela API oficial da Meta (sem custo).

## Como funciona

- `pecas/`: vídeos (Reels), carrosséis, posts e stories. Ficam públicos pelo GitHub Pages
  (`https://ruidias06111966.github.io/QiDominios-Redes/`), porque a Meta baixa a peça de um endereço público.
- `agenda.json`: o que sai, em que dia e hora (horário de Brasília), com a legenda e as redes.
  Para mudar a agenda, edite `scripts/montar_agenda.py` e rode `python3 scripts/montar_agenda.py`.
- `.github/workflows/publicar.yml`: o robô. Cada execução publica **uma** peça cuja data já passou e que ainda não saiu.
- `cloudflare/disparador.mjs`: Worker do Cloudflare que olha a agenda a cada 5 minutos e aciona o robô quando uma peça vence.
  O agendamento do próprio GitHub fica só de reserva, porque roda umas 4 vezes por dia, em horas aleatórias.
- `publicados.json`: registro do que já saiu (o robô atualiza sozinho). A peça é reservada aqui **antes** de publicar.
  - Se uma rede falhar, o robô tenta de novo só nela, 1 hora depois.
  - Peça com `"emAndamento": true` parada: a execução caiu no meio e ela pode já ter saído. O robô não repete sozinho.
    Conferir nas redes e, se faltar alguma, anotar no registro as que saíram e rodar `publicar-peca` com o id.
- Se a publicação falhar, a rotina fica vermelha em **Actions** e o GitHub manda e-mail.

## Segredo necessário

`META_PAGE_TOKEN`: a chave de acesso da Página do Facebook (que também dá acesso ao Instagram ligado a ela).
Fica em **Settings → Secrets and variables → Actions**. Nunca colocar a chave em arquivo do repositório.

`THREADS_TOKEN`: a chave do Threads, no mesmo lugar. Vence a cada 60 dias (a atual, por volta de 19/02/2027).

`GITHUB_TOKEN`, no **Cloudflare** (Worker `qidominios-redes-disparador` → Settings → Variables and Secrets): chave do GitHub
restrita a este repositório, só com a permissão **Actions: Read and write**. Quando vencer, os disparos voltam a depender do GitHub.

## Publicar o disparador

`cd cloudflare && CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... npx wrangler deploy` (o segredo já salvo continua).

Testes: `node --test scripts/testes.test.mjs`.

## Testar à mão

**Actions → Publicar nas redes → Run workflow**:
- `testar-chave`: só mostra o nome da Página e do Instagram (não publica nada);
- `simular`: mostra qual seria a próxima peça;
- `publicar-peca` + id (ex.: `post-qicond`): publica essa peça agora;
- `publicar-proxima`: publica a próxima peça vencida.

## Atenção

- As peças citam a oferta "Implantação grátis até 15/01". Depois de 15/01/2027, não reaproveitar sem refazer a chamada final.
- Nos stories, só o Instagram recebe a peça.
