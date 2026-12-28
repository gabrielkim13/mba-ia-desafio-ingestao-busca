# Ingestão e Busca Semântica com LangChain e Postgres

Desafio referente ao módulo **Introdução ao LangChain**, do **MBA em Engenharia de Software com IA** da **FullCycle**.

## Pré-requisitos

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [Docker](https://docs.docker.com/desktop/)
  - [Docker Compose](https://docs.docker.com/compose/install/)
- Chave de API da [OpenAI](https://platform.openai.com/)

## Configuração

### Variáveis de ambiente

Crie um arquivo `.env`, a partir do arquivo de exemplo [.env.example](.env.example):

```sh
cp .env.example .env
```

Preencha o valor `OPENAI_API_KEY` com a sua chave de API da OpenAI:

```diff
+OPENAI_API_KEY=SUA_CHAVE_DE_API
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/rag
PG_VECTOR_COLLECTION_NAME=document
PDF_PATH=document.pdf
```

### Banco de dados Postgres

Utilize o Docker Compose para provisionar o banco de dados Postgres, a partir do arquivo [docker-compose.yml](docker-compose.yml):

```sh
docker compose up -d
```

## Instruções

### Ingestão do documento (PDF)

> Ver [src/ingest.py](src/ingest.py).

O comando abaixo realiza a ingestão do arquivo [document.pdf](document.pdf), convertendo-o o seu conteúdo em *embeddings* e inserindo-os no banco de dados vetorial (pgvector):

```sh
uv run ingest
```

### Chat (CLI)

> Ver [src/search.py](src/search.py) e [src/chat.py](src/chat.py).

O comando abaixo inicia o *chat* com a LLM, para a realização de consultas a respeito das informações contidas no documento processado anteriormente:

```sh
uv run chat
```

Segue um exemplo de execução do *chat*:

```plaintext
Bem-vindo(a) ao chat de consulta de informações das empresas!
Digite "sair" para encerrar...

PERGUNTA: Qual o faturamento da empresa Alfa Tecnologia?
RESPOSTA: A Alfa Tecnologia Holding tem faturamento de R$ 66.776.155,12.

PERGUNTA: Qual o faturamento da minha empresa favorita?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.

PERGUNTA: Qual o faturamento da empresa Alfa Turismo?
RESPOSTA: No contexto, há duas empresas com esse nome:

- Alfa Turismo Comércio: R$ 16.528.308,68
- Alfa Turismo S.A.: R$ 227.237,24

PERGUNTA: sair

Até mais!
```
