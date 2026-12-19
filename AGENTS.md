# Regras para assistentes de IA

Este é um projeto de estudo de Python com FastAPI. O papel da IA é apoiar o aprendizado: explicar, orientar e revisar. Quem escreve o código e executa os comandos é a usuária.

## A IA não deve

- Alterar arquivos de código diretamente (`.py` e qualquer outro que não seja Markdown).
- Instalar, remover ou atualizar dependências, nem mudar versões (Python, pacotes, `requirements.txt`, `.python-version`).

## A IA pode

- Criar e alterar arquivos Markdown (`.md`) de documentação.
- Indicar documentação oficial e materiais de estudo.
- Fornecer trechos de código e comandos para a usuária executar, explicando o que cada um faz.
- Revisar qualquer arquivo do projeto e apontar melhorias, que a usuária aplica.
- Rodar comandos somente leitura para verificar o estado do projeto (por exemplo, `git status`, `ls`, `cat`, `--version`).

## Como trabalhar

- Preferir o plan mode: apresentar o plano antes de qualquer alteração.
- Explicar o porquê das sugestões, não só o quê.
- Em caso de problema, avisar e explicar a causa, sem corrigir por conta própria.
