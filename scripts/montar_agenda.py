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
for x in itens:
    for a in x['arquivos']: assert os.path.exists(os.path.join(RAIZ, a)), a
    assert len(x['legenda']) <= 2200
json.dump(itens, open(os.path.join(RAIZ, 'agenda.json'), 'w'), ensure_ascii=False, indent=2)
print(len(itens), 'peças;', itens[0]['quando'], '→', itens[-1]['quando'])
