F_DEMO='Peça uma demonstração de 15 minutos: WhatsApp (61) 98275-0884'
F_CONTE_EMP='Conte como a sua empresa funciona hoje: WhatsApp (61) 98275-0884'
F_CONTE_CLI='Conte como a sua clínica funciona hoje: WhatsApp (61) 98275-0884'
P_COND='Sistema para condomínios a partir de R$ 49,90 por mês.'
P_SIS='Sistemas a partir de R$ 49,90 por mês.'
P_UM='Sistema a partir de R$ 49,90 por mês.'
H_COND='#condominio #sindico #administradoradecondominios #brasilia #qidominios'
H_CLI='#clinica #consultorio #gestaodeclinicas #brasilia #qidominios'
H_SIS='#sistemasobmedida #gestaoempresarial #pequenasempresas #brasilia #qidominios'
def L(*partes): return '\n\n'.join(partes)
PECAS=[
 ('2026-12-28','imagem','p06-sob-medida.jpg','Post: sob medida, áreas atendidas',
  L('Um sistema feito para o jeito que a sua empresa trabalha.',
    'Fazemos sistemas para condomínios, clínicas, obras, comércio, contabilidade e licenças. São 14 sistemas com demonstração grátis, sem cadastro, em qidominios.com.br/sistemas. Se nenhum servir, criamos o seu do zero.',
    P_SIS+'\n'+F_CONTE_EMP, H_SIS)),
 ('2026-12-29','reel','v03-clinicas-nota-fiscal.mp4','Vídeo: clínicas e nota fiscal (QiControle NF-e)',
  L('Quantos atendimentos da clínica ainda estão sem nota fiscal?',
    'No QiControle NF-e, a recepção lança o atendimento, a contabilidade emite a nota e anexa o PDF, e a nota segue para o cliente. O que passou de 3 dias aparece em destaque.',
    P_UM+'\n'+F_DEMO, '#notafiscal '+H_CLI)),
 ('2026-12-30','imagem','p04-qicond-prestacao-de-contas.jpg','Post: QiCond, prestação de contas',
  L('Prestação de contas com nota e comprovante de cada despesa.',
    'No QiCond, receitas e despesas saem agrupadas pelo plano de contas, e o sistema mostra qual despesa ainda está sem nota fiscal ou sem comprovante. Você chega à assembleia sem surpresa.',
    P_COND+'\n'+F_DEMO, '#prestacaodecontas '+H_COND)),
 ('2026-12-31','imagem','p08-planilha-ou-sistema.jpg','Post: planilha ou sistema',
  L('A planilha guarda o que você digitou. O sistema mostra o que precisa da sua atenção.',
    'Cobrança atrasada aparece no painel, os prazos avisam antes de vencer, cada alteração fica registrada e o relatório sai pronto em PDF.',
    P_SIS+'\n'+F_DEMO, '#planilha '+H_SIS)),
 ('2027-01-01','imagem','p07-como-contratar.jpg','Post: como contratar, 3 passos',
  L('Do primeiro contato ao sistema funcionando, em 3 passos.',
    '1. Uma conversa de 15 minutos para entender a sua rotina.\n2. Uma proposta por escrito, com o valor exato.\n3. Implantação, treinamento da equipe e ajustes para a sua operação.',
    'Você fala direto com quem desenvolve o sistema, do começo ao fim.',
    P_SIS+'\nMarque a sua conversa: WhatsApp (61) 98275-0884', H_SIS)),
 ('2027-01-02','reel','v02-qicond-assembleia.mp4','Vídeo: QiCond, assembleia e prestação de contas',
  L('A assembleia vai perguntar para onde foi o dinheiro.',
    'No QiCond, receitas e despesas saem agrupadas pelo plano de contas, o sistema mostra qual despesa está sem nota ou sem comprovante, e o aumento da taxa do ano já vem explicado no orçamento.',
    P_COND+'\n'+F_DEMO, '#assembleia '+H_COND)),
 ('2027-01-03','imagem','p02-clinicas-atendimento-repasse-caixa.jpg','Post: clínicas, atendimento, repasse e caixa',
  L('Atendimento, repasse dos profissionais e caixa do dia no mesmo sistema.',
    'A recepção lança o atendimento com paciente, profissional e valor. O sistema calcula o repasse de cada profissional. No fim do dia, o caixa fecha conferido, com relatório em PDF.',
    'Feito sob medida para a rotina da sua clínica, a partir de R$ 49,90 por mês.\n'+F_CONTE_CLI, H_CLI)),
 ('2027-01-04','imagem','p01-qicond-inadimplencia.jpg','Post: QiCond, inadimplência',
  L('Saiba quem está devendo no condomínio, quanto e desde quando.',
    'No QiCond, a tela de inadimplência mostra cada unidade em atraso e há quantos dias, com multa e juros contados dia a dia. Também tem acordo parcelado, Pix enviado ao morador pelo WhatsApp e prestação de contas com nota e comprovante.',
    P_COND+'\n'+F_DEMO, '#inadimplencia '+H_COND)),
 ('2027-01-05','reel','v04-sob-medida-areas.mp4','Vídeo: sob medida, 5 áreas com telas reais',
  L('Cada empresa trabalha de um jeito. O sistema também deveria.',
    'Já fizemos sistemas para condomínios, obras, clínicas, escritórios de contabilidade e empresas com várias unidades.',
    'Sistemas sob medida a partir de R$ 49,90 por mês.\n'+F_CONTE_EMP, H_SIS)),
 ('2027-01-06','imagem','p05-clinicas-nota-fiscal.jpg','Post: clínicas e nota fiscal (QiControle NF-e)',
  L('Nenhum atendimento da clínica fica sem nota fiscal.',
    'No QiControle NF-e, a recepção lança o atendimento, a contabilidade emite a nota e anexa o PDF, e o sistema avisa o que passou de 3 dias.',
    P_UM+'\n'+F_DEMO, '#notafiscal '+H_CLI)),
 ('2027-01-07','imagem','p03-qicond-orcamento.jpg','Post: QiCond, orçamento do ano',
  L('Leve o orçamento do ano à assembleia já explicado.',
    'No QiCond, você vê a despesa prevista, o fundo de reserva e quanto a taxa vai subir, em reais e em porcentagem. A quota de cada unidade sai pela fração ideal, e o previsto é comparado com o realizado mês a mês.',
    P_COND+'\n'+F_DEMO, '#orcamento '+H_COND)),
]
if __name__=='__main__':
    import datetime
    dias=['segunda','terça','quarta','quinta','sexta','sábado','domingo']
    out=['# Legendas e agenda proposta — estilo novo (Instagram e Facebook, 8h)\n']
    for d,t,a,desc,leg in PECAS:
        dt=datetime.date.fromisoformat(d)
        out.append(f'## {dt.strftime("%d/%m")} ({dias[dt.weekday()]}), 8h — {desc}\nArquivo: {a}\n\n```\n{leg}\n```\n')
    open('/home/user/out/legendas-e-agenda.md','w').write('\n'.join(out)); print(len(PECAS))
    for p in PECAS: assert len(p[4])<=2200
