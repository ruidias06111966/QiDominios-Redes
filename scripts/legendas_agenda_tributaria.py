# Agenda tributária do mês (pedido do Rui, 01/01/2027). Cada mês: (id, dia, hora do reel, hora do story, pasta, legenda).
# Publicar só com o sim do Rui para aquele mês.
MESES = [
    ('2027-01', '2027-01-02', '10:00', '10:30', 'pecas/agenda-tributaria/2027-01', 'Janeiro começou com prazo da Receita já no dia 15.\n\nPreparei a Agenda Tributária de Janeiro 2027 com os prazos federais para MEI, Simples Nacional, Lucro Presumido e Real, e empregadores, conferidos na Agenda Tributária da Receita Federal.\n\n- 15/01: eSocial, EFD-Reinf e INSS do MEI\n- 20/01: DAS do Simples e do MEI, FGTS Digital, INSS e IRRF da folha\n- 25/01: PIS, Cofins e IPI\n- 29/01: DCTFWeb, IRPJ/CSLL do 4º trimestre e último dia da opção pelo SIMEI\n\nBaixe a agenda completa em PDF, grátis: qidominios.com.br/agenda-tributaria (link na bio)\n\nConteúdo informativo. Confira a situação da sua empresa com o seu contador.\n\n#agendatributaria #simplesnacional #mei #contabilidade #reformatributaria #qidominios'),
]

# Repetição a cada 2 dias às 10h, de 04 a 28/01/2027 (pedido do Rui em 01/01/2027: "Agendar").
# Cada legenda mostra só os prazos que ainda não passaram na data do post.
import datetime as _dt
_PRAZOS = [
    (15, '- 15/01: eSocial, EFD-Reinf e INSS do MEI'),
    (20, '- 20/01: DAS do Simples e do MEI, FGTS Digital, INSS e IRRF da folha'),
    (25, '- 25/01: PIS, Cofins e IPI'),
    (29, '- 29/01: DCTFWeb, IRPJ/CSLL do 4º trimestre e último dia da opção pelo SIMEI'),
]
_BASE = MESES[0][5]
def _legenda_jan(dia):
    linhas = [t for d, t in _PRAZOS if d >= dia]
    proximo = [d for d, t in _PRAZOS if d >= dia][0]
    txt = _BASE
    if proximo != 15:
        txt = txt.replace('Janeiro começou com prazo da Receita já no dia 15.', f'Próximo prazo da Receita em janeiro: dia {proximo}.')
    bloco_antigo = '\n'.join(t for d, t in _PRAZOS)
    assert bloco_antigo in txt
    return txt.replace(bloco_antigo, '\n'.join(linhas))
REPETIR = [('2027-01', f'2027-01-{d:02d}', '10:00', 'pecas/agenda-tributaria/2027-01', _legenda_jan(d)) for d in range(4, 29, 2)]
