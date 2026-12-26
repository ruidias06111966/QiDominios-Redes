# CLAUDE.md

## Economia de uso (gastar menos)

Regras para o Claude Code gastar menos neste repositório:

- Leia só os arquivos que a tarefa precisa. Procure antes com busca (grep/rg) e, em arquivo grande, leia só o trecho que interessa.
- Não releia um arquivo que já leu na mesma conversa, a não ser que ele tenha mudado.
- Antes de uma mudança grande (várias telas, banco de dados ou migração), mostre um plano curto e espere o "pode" do Rui.
- Responda curto e direto. Quando mudar só um trecho, mostre só o trecho, não o arquivo inteiro.
- Rode testes, lint e build só do que mudou, quando o projeto permitir.
- Não instale pacote nem crie arquivo que a tarefa não pediu.
- Para tarefa simples (texto, ajuste pequeno, pergunta rápida), lembre o Rui de que ele pode trocar para um modelo mais leve com `/model`.
- Quando a tarefa terminar e o próximo assunto for outro, lembre o Rui de usar `/clear`, porque uma conversa longa fica mais cara.
