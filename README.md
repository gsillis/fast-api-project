# FastAPI Project

Projeto de estudo de Python com FastAPI.

## Pré-requisitos

- macOS (testado em Apple Silicon)
- [Homebrew](https://brew.sh)

O projeto não usa o Python que vem com o macOS (`/usr/bin/python3`, 3.9.6), e o setup abaixo não altera essa instalação.

## Stack e versões

| Ferramenta | Versão |
|---|---|
| uv | 0.14.0 |
| Python | 3.14 (3.14.11) |
| FastAPI | 0.168.3 |
| Uvicorn | 0.58.0 |
| Pydantic | 2.14.4 |
| Starlette | 1.11.0 |

## Setup do ambiente

### 1. Instalar o uv

Pode rodar de qualquer pasta. Só precisa ser feito uma vez por máquina.

```bash
brew install uv
```

Instala o [uv](https://docs.astral.sh/uv/) no sistema (`/opt/homebrew/bin/uv`). O uv gerencia três coisas: versões do Python, ambientes virtuais e pacotes. Ele substitui o uso separado de `pyenv`, `venv` e `pip`.

### 2. Instalar o Python 3.14

Pode rodar de qualquer pasta. Só precisa ser feito uma vez por máquina.

```bash
uv python install 3.14
```

Baixa o CPython 3.14 para `~/.local/share/uv/python/`. Essa instalação é independente do Python do macOS e não substitui o `python3` do sistema.

### 3. Criar o ambiente virtual

Rode na raiz do projeto.

```bash
uv venv --python 3.14
```

Cria a pasta `.venv/` com uma cópia isolada do Python 3.14. As dependências do projeto são instaladas ali, sem afetar outros projetos nem o sistema.

### 4. Ativar o ambiente virtual

Rode na raiz do projeto.

```bash
source .venv/bin/activate
```

Faz o terminal atual usar o Python e os pacotes da `.venv`. Repita a cada terminal novo. Para desativar, use `deactivate`.

### 5. Instalar as dependências

Rode na raiz do projeto, com a `.venv` ativa.

```bash
uv pip install -r requirements.txt
```

Instala as versões exatas listadas no `requirements.txt` (59 pacotes, contando as dependências indiretas).

## O que é instalado

A dependência principal é `fastapi[standard]`. O extra `[standard]` inclui o FastAPI e um conjunto de pacotes que ele usa com frequência:

- **FastAPI**: framework web para construir APIs.
- **fastapi-cli**: linha de comando do FastAPI.
- **Uvicorn**: servidor ASGI que executa a aplicação.
- **Pydantic**: validação de dados e definição de modelos a partir de type hints.
- **Starlette**: base web sobre a qual o FastAPI é construído.
- **httpx**: cliente HTTP.
- **jinja2**: motor de templates.
- **python-multipart**: leitura de formulários e uploads de arquivos.
- **email-validator**: validação de endereços de e-mail.

## Arquivos de configuração do ambiente

- **`.python-version`**: contém `3.14`. Fixa a versão do Python que o uv usa neste projeto.
- **`requirements.txt`**: lista todas as dependências com versões exatas, para que o ambiente seja reproduzido igual em qualquer máquina.

## Atualizar dependências

Depois de instalar um pacote novo, atualize o `requirements.txt`:

```bash
uv pip install <pacote>
```

```bash
uv pip freeze > requirements.txt
```

## Troubleshooting

### Conferir o ambiente

Com a `.venv` ativa:

```bash
python --version
```

Deve mostrar `Python 3.14.x`.

```bash
which python
```

Deve apontar para `.venv/bin/python` dentro do projeto.

### Biblioteca incompatível com o Python 3.14

Se alguma biblioteca ainda não suportar o Python 3.14, volte para o 3.13:

```bash
uv python install 3.13
```

```bash
rm -rf .venv
```

```bash
uv venv --python 3.13
```

```bash
echo "3.13" > .python-version
```

```bash
source .venv/bin/activate
```

```bash
uv pip install -r requirements.txt
```
