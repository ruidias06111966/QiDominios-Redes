# qidominios-redes

Publicação automática das peças da QiDomínios no **Instagram** e na **Página do Facebook**, pela API oficial da Meta (sem custo).

## Como funciona

- `pecas/`: vídeos (Reels), carrosséis, posts e stories. Ficam públicos pelo GitHub Pages
  (`https://ruidias06111966.github.io/QiDominios-Redes/`), porque a Meta baixa a peça de um endereço público.
- `agenda.json`: o que sai, em que dia e hora (horário de Brasília), com a legenda e as redes.
  Para mudar a agenda, edite `scripts/montar_agenda.py` e rode `python3 scripts/montar_agenda.py`.
- `.github/workflows/publicar.yml`: pede para rodar a cada 10 minutos (o GitHub pula parte dos disparos) e publica **uma** peça cuja data já passou e que ainda não saiu.
- `publicados.json`: registro do que já saiu (o robô atualiza sozinho). Se uma rede falhar, a próxima rodada tenta de novo só nela.
- Se a publicação falhar, a rotina fica vermelha em **Actions** e o GitHub manda e-mail.

## Segredo necessário

`META_PAGE_TOKEN`: a chave de acesso da Página do Facebook (que também dá acesso ao Instagram ligado a ela).
Fica em **Settings → Secrets and variables → Actions**. Nunca colocar a chave em arquivo do repositório.

## Testar à mão

**Actions → Publicar nas redes → Run workflow**:
- `testar-chave`: só mostra o nome da Página e do Instagram (não publica nada);
- `simular`: mostra qual seria a próxima peça;
- `publicar-peca` + id (ex.: `post-qicond`): publica essa peça agora;
- `publicar-proxima`: publica a próxima peça vencida.

## Atenção

- As peças citam a oferta "Implantação grátis até 15/01". Depois de 15/01/2027, não reaproveitar sem refazer a chamada final.
- O Threads fica para uma segunda etapa (outra chave, que vence a cada 60 dias).
