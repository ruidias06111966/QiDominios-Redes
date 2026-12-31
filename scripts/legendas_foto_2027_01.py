# Estilo Foto (escolhido pelo Rui em 30/12/2026): uma peça por dia às 8h, de 08 a 15/01/2027, nas três redes.
# Fotos do Unsplash já registradas em src/content/imagens.ts do site. Gerador em scripts/estilo_foto/.
def L(titulo, texto, demo, tags):
    teste = f'Teste grátis, sem cadastro: {demo}.qidominios.com.br\n' if demo else 'Conheça: qidominios.com.br\n'
    return f'{titulo}\n\n{texto}\n\n{teste}WhatsApp: (61) 98275-0884\n\n{tags} #sistemasobmedida #qidominios'
PECAS = [
 ('2027-01-08', 'imagem', 'obras.jpg', L('Obra de dia. Contas à noite.', 'O QiObras mostra o orçado, o gasto e o pago em cada fase da obra, sem você somar nota à mão. Cronograma, compras e diário de obra ficam no mesmo lugar.', 'demo-obras', '#construcaocivil #gestaodeobras #construtora')),
 ('2027-01-09', 'reel', 'chaves.mp4', L('A chave tem lugar. O serviço também.', 'No QiKey Pro, cada atendimento vira uma ordem de serviço, com técnico e horário na agenda. Estoque e financeiro ficam na mesma central.', 'demo-chaveiros', '#chaveiro #ordemdeservico #prestadordeservico')),
 ('2027-01-10', 'imagem', 'contabil.jpg', L('Digitou no financeiro. Digitou de novo.', 'No QiContábil, a conta a pagar ou a receber já gera a provisão contábil, e o extrato do banco é conciliado no mesmo sistema.', 'demo-contabil', '#contabilidade #contador #financeiro')),
 ('2027-01-11', 'imagem', 'licencas.jpg', L('Assinar é rápido. Lembrar do prazo, não.', 'O QiLicenciamento reúne as licenças de todas as unidades e mostra o que vence nos próximos 90 e 60 dias, a tempo de protocolar a renovação.', 'demo-licenciamento', '#alvara #licenciamento #gestaoempresarial')),
 ('2027-01-12', 'imagem', 'mensalidades.jpg', L('Quem já pagou este mês?', 'O QiGestão Assinaturas mostra quem está em atraso e manda os lembretes por e-mail antes do vencimento, no dia e depois. Multa e juros saem calculados.', 'demo-assinaturas', '#mensalidade #cobranca #escritoriocontabil')),
 ('2027-01-13', 'imagem', 'clinicas.jpg', L('Atendeu hoje. E a nota fiscal?', 'No QiControle NF-e, a recepção registra o atendimento, a contabilidade emite a nota e anexa o PDF. A fila mostra o que falta emitir, do mais antigo para o mais novo.', 'demo-controle-nfe', '#notafiscal #clinica #contabilidade')),
 ('2027-01-14', 'imagem', 'comercio.jpg', L('Quanto você ganha em cada produto?', 'O QiComércio calcula o lucro de cada produto já com o frete e a taxa do cartão. Vendas, estoque, caixa e crediário no mesmo lugar, até sem internet.', 'demo-comercio', '#comercio #varejo #lojista')),
 ('2027-01-15', 'reel', 'sob-medida.mp4', L('Feito sob medida. Como o seu trabalho.', 'Você conta como a sua empresa trabalha e nós criamos o sistema para ela, a partir de R$ 49,90 por mês. O valor exato vem na proposta.', '', '#pequenasempresas #gestao')),
]
