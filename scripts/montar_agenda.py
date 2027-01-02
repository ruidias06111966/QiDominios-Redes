# Gera agenda.json (horário de Brasília). Rodar de novo só se mudar a lista abaixo.
import json, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIS = {
 'qicond': ('QiCond', 'Cobrança do condomínio ainda na planilha?', 'Com o QiCond, as taxas saem com multa e juros contados dia a dia, o orçamento do ano é comparado mês a mês e a prestação de contas já vai com nota e comprovante.', 'demo-condominios', 'qicond', '#sindico #condominio #administradoradecondominio'),
 'qigestao-assinaturas': ('QiGestão Assinaturas', 'Você sabe quem já pagou a mensalidade este mês?', 'O QiGestão Assinaturas mostra quem pagou, quem está em atraso e quanto cada serviço realmente dá de lucro, com faturas e Pix.', 'demo-assinaturas', 'qigestao-assinaturas', '#mensalidade #escritoriocontabil #gestaofinanceira'),
 'qikey-pro': ('QiKey Pro', 'Atendimento, estoque e cobrança no caderno?', 'O QiKey Pro junta ordem de serviço, agenda dos técnicos, estoque, faturas e recebimentos num lugar só.', 'demo-chaveiros', 'qikey-pro', '#chaveiro #servicostecnicos #ordemdeservico'),
 'qipadarias': ('QiPadarias', 'O caixa da padaria fecha certo no fim do dia?', 'O QiPadarias faz a venda rápida no balcão, por unidade e por quilo, com troco calculado e fechamento de caixa com conferência.', 'demo-padarias', 'qipadarias', '#padaria #panificacao #frentedecaixa'),
 'qicontabil': ('QiContábil', 'O extrato do banco não bate com os lançamentos?', 'O QiContábil junta contabilidade e financeiro: contas a pagar e a receber com conciliação do extrato, e balancete, DRE e fluxo de caixa em Excel e PDF.', 'demo-contabil', 'qicontabil', '#contabilidade #financeiro #conciliacaobancaria'),
 'qitupper': ('QiTupper Pro', 'Ainda cobra parcela uma a uma no WhatsApp?', 'O QiTupper Pro organiza vendas, estoque e parcelas a receber, com vitrine, revista do mês e promoções pelo WhatsApp para quem aceitou receber.', 'demo-tupper', 'qitupper', '#tupperware #revendedora #consultoratupperware'),
}
PRECO = 'Sistemas a partir de R$ 49,90 por mês, com implantação grátis para contratos fechados até 15/01/2027.'
RODAPE = 'WhatsApp: (61) 98275-0884'
def leg_sis(k, abertura):
    n, g, t, demo, slug, tags = SIS[k]
    return f"{g}\n\n{abertura or t}\n\nTeste grátis, sem cadastro: {demo}.qidominios.com.br (link na bio)\nConheça o sistema: qidominios.com.br/casos/{slug}\n{RODAPE}\n\n{PRECO}\n\n#qidominios #sistemasobmedida #gestao {tags}"
def carr(pasta): return [f'pecas/carrosseis/{pasta}/0{i}.jpg' for i in range(1, 7)]
OFERTA = f"Comece 2027 com o sistema funcionando.\n\nA implantação do sistema é grátis: você paga só a mensalidade, a partir de R$ 49,90. Inclui implantação, treinamento e ajustes para a sua operação.\n\nVale para contratos fechados até 15/01/2027.\nTambém fazemos o cadastro e o registro no sistema (serviço à parte).\n\n{RODAPE}\nTeste antes, sem cadastro: qidominios.com.br/sistemas\n\n#qidominios #sistemasobmedida #gestao #pequenasempresas #empreendedorismo"
INST = f"Prazer, QiDomínios.\n\nDesenvolvemos sistemas sob medida: cada um é único e faz o que a sua empresa precisa, do jeito que você trabalha.\n\nSão 14 sistemas com demonstração grátis, para várias áreas, a partir de R$ 49,90 por mês. E se a sua área não estiver lá, criamos do zero.\n\n{RODAPE}\nqidominios.com.br\n\n#qidominios #sistemasobmedida #desenvolvimentodesoftware #gestaoempresarial"
DICA = {
 'dica-5-sinais': f"5 sinais de que a sua empresa precisa de um sistema. Quantos você reconheceu? Conta nos comentários.\n\nSalve para ler de novo e mande para quem vive apagando incêndio na empresa.\n\n{RODAPE}\n\n{PRECO}\n\n#qidominios #gestao #empreendedorismo #pequenasempresas #organizacao",
 'dica-planilha-x-sistema': f"Planilha ou sistema? Veja o que muda no dia a dia: cobranças, estoque, informação e decisão.\n\nQuer ver um sistema de verdade? São 14 demonstrações grátis, sem cadastro: qidominios.com.br/sistemas (link na bio).\n\n{PRECO}\n\n#qidominios #planilha #gestao #produtividade #empreendedorismo",
 'dica-automacao': f"Automatizar um processo bagunçado só faz o erro acontecer mais rápido.\n\nOs 4 princípios que seguimos antes de automatizar qualquer rotina na sua empresa.\n\nQual processo dá mais trabalho hoje? Conta pra gente.\n\n{RODAPE}\n\n#qidominios #automacao #processos #gestao #produtividade",
}
FB_IG = ['instagram', 'facebook', 'threads']  # Threads só sai quando houver o segredo THREADS_TOKEN
itens = []
def add(id, dia, hora, tipo, arquivos, legenda='', redes=FB_IG):
    itens.append({'id': id, 'quando': f'{dia}T{hora}:00-03:00', 'tipo': tipo, 'arquivos': arquivos, 'legenda': legenda, 'redes': redes})
add('story-oferta', '2026-12-22', '12:30', 'story', ['pecas/oferta/story-oferta.jpg'], redes=['instagram'])
add('reel-oferta', '2026-12-22', '18:30', 'reel', ['pecas/reels/reel-oferta.mp4'], OFERTA)
add('carrossel-institucional', '2026-12-23', '18:30', 'carrossel', carr('institucional'), INST)
plano = [('reel', 'qicond', '2026-12-26'), ('carrossel', 'qicond', '2026-12-27'), ('reel', 'qigestao-assinaturas', '2026-12-28'),
         ('carrossel', 'qigestao-assinaturas', '2026-12-30'), ('reel', 'qikey-pro', '2027-01-02'), ('carrossel', 'qikey-pro', '2027-01-04'),
         ('reel', 'qipadarias', '2027-01-05'), ('carrossel', 'qipadarias', '2027-01-06'), ('reel', 'qicontabil', '2027-01-07'),
         ('carrossel', 'qicontabil', '2027-01-09'), ('reel', 'qitupper', '2027-01-10'), ('carrossel', 'qitupper', '2027-01-11')]
for tipo, k, dia in plano:
    if tipo == 'reel': add(f'reel-{k}', dia, '18:30', 'reel', [f'pecas/reels/reel-{k}.mp4'], leg_sis(k, None))
    else: add(f'carrossel-{k}', dia, '18:30', 'carrossel', carr(k), leg_sis(k, f'Arraste para ver como o {SIS[k][0]} resolve isso, com a tela real do sistema.'))
add('post-oferta', '2026-12-29', '18:30', 'imagem', ['pecas/oferta/post-oferta.jpg'], OFERTA)
add('dica-5-sinais', '2027-01-03', '18:30', 'carrossel', carr('dica-5-sinais'), DICA['dica-5-sinais'])
add('dica-planilha-x-sistema', '2027-01-08', '18:30', 'carrossel', carr('dica-planilha-x-sistema'), DICA['dica-planilha-x-sistema'])
add('dica-automacao', '2027-01-12', '18:30', 'carrossel', carr('dica-automacao'), DICA['dica-automacao'])
for k, dia in [('qicond', '2027-01-05'), ('qigestao-assinaturas', '2027-01-07'), ('qikey-pro', '2027-01-09'), ('qipadarias', '2027-01-11'), ('qicontabil', '2027-01-13'), ('qitupper', '2027-01-14')]:
    add(f'post-{k}', dia, '12:30', 'imagem', [f'pecas/posts/post-{k}.jpg'], leg_sis(k, 'Tela real do sistema, com dados de exemplo.'))
add('story-oferta-reta-final', '2027-01-14', '18:30', 'story', ['pecas/oferta/story-oferta.jpg'], redes=['instagram'])
add('story-oferta-ultima', '2027-01-15', '09:30', 'story', ['pecas/oferta/story-oferta.jpg'], redes=['instagram'])
itens.sort(key=lambda x: x['quando'])
# Pedido do Rui (21/12/2026): publicar também nos feriados, uma peça por dia às 18h30, sem dias vazios.
# Os stories mantêm o horário; o post-qicond já saiu no teste e fica onde está.
import datetime as _dt
_fixos = {'story-oferta', 'story-oferta-reta-final', 'story-oferta-ultima', 'post-qicond'}
_d = _dt.date(2026, 12, 22)
for _x in itens:
    if _x['id'] in _fixos:
        continue
    _x['quando'] = f'{_d.isoformat()}T18:30:00-03:00'
    _d += _dt.timedelta(days=1)
itens.sort(key=lambda x: x['quando'])
# Posts novos coloridos (21/12/2026, pedido do Rui): um por dia às 19h40, a partir de hoje.
# O robô roda aos 17 min de cada hora, então saem por volta das 20h17 (depois da peça das 18h30).
_R = '\n\nWhatsApp: (61) 98275-0884 · qidominios.com.br\n\n#sistemasobmedida #gestaoempresarial #pequenasempresas #qidominios'
NOVOS = [
 ('01-preco', 'Um sistema feito para a sua empresa custa menos do que você imagina: sistemas a partir de R$ 49,90 por mês. O valor exato vem na proposta, depois de uma conversa sobre o que o sistema precisa fazer. Implantação grátis para contratos fechados até 15/01/2027.'),
 ('02-sob-medida', 'Um sistema único, feito para você. Exclusivo, do seu jeito, focado nos problemas reais e pronto para crescer junto com o negócio. Você diz o que precisa; nós transformamos a sua rotina em um sistema que trabalha a seu favor.'),
 ('03-servicos', 'Tudo o que a sua empresa precisa, num lugar só: implantação, cadastro e lançamentos, contabilidade completa, abertura e licenças, criação de sites e inteligência artificial. Cada serviço pode ser contratado em separado.'),
 ('04-sites', 'O site que apresenta a sua empresa e traz clientes: bonito e rápido no celular, WhatsApp a um toque, domínio e e-mail com o seu nome e presença no Google. Cuidamos de tudo, inclusive da manutenção.'),
 ('05-ia', 'IA trabalhando na rotina da sua empresa: atendimento automático, leitura de documentos, relatórios e tarefas repetitivas. Mostramos onde ela ajuda de verdade e treinamos a sua equipe. Os dados da sua empresa continuam seus.'),
 ('06-como-contratar', 'Do pedido ao sistema funcionando, em 5 passos: conversa e diagnóstico, proposta sob medida, desenvolvimento com validações, implantação e treinamento, suporte e evolução. Você acompanha cada etapa.'),
 ('07-situacoes', 'Planilhas soltas, sistema pronto que manda em você, decisões no escuro e controles manuais com erro. Seu negócio não cabe num sistema de prateleira. Um sistema feito para a sua rotina resolve.'),
 ('08-areas', 'Já fizemos sistemas para diversas áreas: condomínios, comércio, contabilidade, saúde, restaurantes, obras e muito mais. São 14 sistemas com demonstração grátis, sem cadastro. E a sua área também cabe aqui.'),
]
for _i, (_n, _t) in enumerate(NOVOS):
    _dia = (_dt.date(2026, 12, 21) + _dt.timedelta(days=_i)).isoformat()
    add('novo-' + _n, _dia, '19:40', 'imagem', [f'pecas/posts-novos/{_n}.jpg'], _t + _R)
itens.sort(key=lambda x: x['quando'])
# Vídeos com voz e música (21/12/2026, pedido do Rui): hoje às 19h e depois um por dia às 12h, até 30/12.
VIDEOS_VOZ = [
 [
  "v01-preco",
  "Um sistema feito para a sua empresa custa menos do que você imagina: a partir de R$ 49,90 por mês. Implantação grátis para contratos fechados até 15/01/2027."
 ],
 [
  "v02-sob-medida",
  "Um sistema único, feito para você: exclusivo, do seu jeito e pronto para crescer junto com o negócio."
 ],
 [
  "v03-servicos",
  "Implantação, cadastro e lançamentos, contabilidade, abertura e licenças, sites e inteligência artificial. Cada serviço pode ser contratado em separado."
 ],
 [
  "v04-sites",
  "O site que apresenta a sua empresa e traz clientes: rápido no celular, WhatsApp a um toque, domínio e e-mail com o seu nome e presença no Google."
 ],
 [
  "v05-ia",
  "IA trabalhando na rotina da sua empresa: atendimento automático, leitura de documentos e tarefas repetitivas. Os dados continuam seus."
 ],
 [
  "v06-como-contratar",
  "Do pedido ao sistema funcionando, em 5 passos, com você acompanhando cada etapa."
 ],
 [
  "v07-situacoes",
  "Planilhas soltas, retrabalho, decisões no escuro e controles manuais com erro. Um sistema feito para a sua rotina resolve."
 ],
 [
  "v08-areas",
  "Já fizemos sistemas para condomínios, comércio, contabilidade, saúde, restaurantes, obras e muito mais. 14 sistemas com demonstração grátis."
 ],
 [
  "v09-qicond",
  "Cobrança do condomínio ainda na planilha? O QiCond cuida das taxas, dos acordos e da prestação de contas. Teste grátis: demo-condominios.qidominios.com.br"
 ],
 [
  "v10-qitupper",
  "Revendedora Tupperware: vendas, estoque e parcelas a receber num lugar só, com vitrine, revista e promoções pelo WhatsApp. Teste grátis: demo-tupper.qidominios.com.br"
 ]
]
for _i, (_n, _t) in enumerate(VIDEOS_VOZ):
    _dia = (_dt.date(2026, 12, 21) + _dt.timedelta(days=_i)).isoformat()
    add('voz-' + _n, _dia, '19:00' if _i == 0 else '12:00', 'reel', [f'pecas/videos-voz/{_n}.mp4'], _t + _R)
itens.sort(key=lambda x: x['quando'])
# Estilo novo, fundo claro e tela real (27/12/2026, pedido do Rui): vídeo do QiCond com música
# (Bach, Prelúdio em Dó, BWV 846, gerado por nós), em 27/12 às 8h, só no Instagram e no Facebook.
LEG_QICOND_2027 = ("Quem está devendo no condomínio?\n\n"
 "No QiCond, o total em atraso aparece no painel. Por unidade, você vê há quantos dias a cobrança está em aberto, "
 "com multa e juros já calculados. E o lembrete com o Pix vai para o morador pelo WhatsApp.\n\n"
 "Sistema para condomínios a partir de R$ 49,90 por mês.\n"
 "Peça uma demonstração de 15 minutos: WhatsApp (61) 98275-0884\n\n"
 "#condominio #sindico #administradoradecondominios #gestaodecondominio #brasilia")
add('estilo2027-video-qicond-inadimplencia', '2026-12-27', '08:00', 'reel',
    ['pecas/estilo-2027/video-qicond-inadimplencia.mp4'], LEG_QICOND_2027, redes=['instagram', 'facebook'])
itens.sort(key=lambda x: x['quando'])
# Estilo novo, mais 11 peças (27/12/2026, pedido do Rui): uma por dia às 8h, de 28/12 a 07/01, só Instagram e Facebook.
# Legendas em scripts/legendas_estilo2027.py.
import sys as _sys; _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legendas_estilo2027 import PECAS as _PECAS2027
for _dia, _tipo, _arq, _desc, _leg in _PECAS2027:
    # A partir de 30/12 também no Threads (pedido do Rui, 29/12/2026). As de 28 e 29/12 já tinham saído.
    _redes = ['instagram', 'facebook', 'threads'] if _dia >= '2026-12-30' else ['instagram', 'facebook']
    add('estilo2027-' + _arq.rsplit('.', 1)[0], _dia, '08:00', _tipo, [f'pecas/estilo-2027/{_arq}'], _leg, redes=_redes)
itens.sort(key=lambda x: x['quando'])
# Capas 9:16 do Rui (29/12/2026): uma por dia às 12h, de 29/12 a 05/01, nas três redes.
from legendas_capas_2026_12_29 import CAPAS as _CAPAS
for _dia, _arq, _leg in _CAPAS:
    add('capa2912-' + _arq.rsplit('.', 1)[0], _dia, '12:00', 'reel', [f'pecas/capas-2026-12-29/{_arq}'], _leg, redes=['instagram', 'facebook', 'threads'])
itens.sort(key=lambda x: x['quando'])
# Semana de 30/12/2026 a 05/01/2027 (pedido do Rui): 3 vídeos dele + 4 novos, às 15h, Instagram e Facebook.
from legendas_semana_2026_12_30 import PECAS as _SEMANA
for _dia, _arq, _leg in _SEMANA:
    # A partir de 01/01 também no Threads (pedido do Rui, 31/12/2026).
    _r = ['instagram', 'facebook', 'threads'] if _dia >= '2027-01-01' else ['instagram', 'facebook']
    add('semana3012-' + _arq.rsplit('.', 1)[0], _dia, '15:00', 'reel', [f'pecas/semana-2026-12-30/{_arq}'], _leg, redes=_r)
itens.sort(key=lambda x: x['quando'])
# Estilo Foto (30/12/2026, escolha do Rui): uma por dia às 8h, de 08 a 15/01, nas três redes.
from legendas_foto_2027_01 import PECAS as _FOTO
for _dia, _tipo, _arq, _leg in _FOTO:
    add('foto2701-' + _arq.rsplit('.', 1)[0], _dia, '08:00', _tipo, [f'pecas/foto-2027-01/{_arq}'], _leg, redes=['instagram', 'facebook', 'threads'])
itens.sort(key=lambda x: x['quando'])
# Estilo 2027, lote 2 (aprovado pelo Rui em 01/01/2027): uma por dia às 8h, de 16 a 27/01, nas três redes.
from legendas_estilo2027_lote2 import PECAS as _PECAS2027B
for _dia, _tipo, _arq, _desc, _leg in _PECAS2027B:
    add('estilo2027b-' + _arq.rsplit('.', 1)[0], _dia, '08:00', _tipo, [f'pecas/estilo-2027-lote2/{_arq}'], _leg, redes=['instagram', 'facebook', 'threads'])
itens.sort(key=lambda x: x['quando'])
# Agenda tributária do mês (aprovado pelo Rui em 01/01/2027 para janeiro): reel nas três redes e story só no Instagram.
from legendas_agenda_tributaria import MESES as _AGT
for _m, _dia, _h_reel, _h_story, _pasta, _leg in _AGT:
    _nome = {'01': 'janeiro'}[_m[5:]] + '-' + _m[:4]
    add(f'agenda-tributaria-{_m}-reel', _dia, _h_reel, 'reel', [f'{_pasta}/reel-agenda-{_nome}.mp4'], _leg, redes=['instagram', 'facebook', 'threads'])
    add(f'agenda-tributaria-{_m}-story', _dia, _h_story, 'story', [f'{_pasta}/story-agenda-{_nome}.jpg'], redes=['instagram'])
itens.sort(key=lambda x: x['quando'])
from legendas_agenda_tributaria import REPETIR as _AGT_R
for _m, _dia, _h, _pasta, _leg in _AGT_R:
    _nome = {'01': 'janeiro'}[_m[5:]] + '-' + _m[:4]
    add(f'agenda-tributaria-{_m}-reel-{_dia[8:]}', _dia, _h, 'reel', [f'{_pasta}/reel-agenda-{_nome}.mp4'], _leg, redes=['instagram', 'facebook', 'threads'])
itens.sort(key=lambda x: x['quando'])
for x in itens:
    for a in x['arquivos']: assert os.path.exists(os.path.join(RAIZ, a)), a
    assert len(x['legenda']) <= 2200
json.dump(itens, open(os.path.join(RAIZ, 'agenda.json'), 'w'), ensure_ascii=False, indent=2)
print(len(itens), 'peças;', itens[0]['quando'], '→', itens[-1]['quando'])
