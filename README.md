# Desafio Técnico #01 — MBA em Engenharia de Software com IA | Full Cycle

**Assunto:** Ingestão e Busca Semântica com LangChain e Postgres  
**Autor:** Hugo Carvalho

---

## 🎯 Objetivo do Desafio

Desenvolver um software capaz de:
1.  **Ingestão:** Ler um arquivo PDF e salvar suas informações em um banco de dados PostgreSQL com extensão **pgVector**.
2.  **Busca:** Permitir que o usuário faça perguntas via **linha de comando (CLI)** e receba respostas baseadas apenas no conteúdo do PDF.

---

## 📋 Sobre o Projeto

Sistema de busca semântica (RAG — _Retrieval Augmented Generation_) que lê um arquivo PDF, armazena seu conteúdo como vetores em um banco PostgreSQL com extensão pgVector, e responde perguntas via linha de comando com base exclusivamente no conteúdo do documento.

### Fluxo do sistema

```
PDF → Chunks → Embeddings → PGVector → Busca Vetorial → LLM → Resposta
```

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|-----------|-----|
| Python 3.11+ | Linguagem principal |
| LangChain | Framework de orquestração do pipeline RAG |
| PostgreSQL + pgVector | Banco de dados vetorial |
| Docker & Docker Compose | Execução do banco de dados |
| Google Gemini | Embeddings e geração de respostas (LLM) |

---

## 📁 Estrutura do Projeto

```
├── docker-compose.yml       # Banco de dados PostgreSQL + pgVector
├── requirements.txt         # Dependências Python
├── .env.example             # Template das variáveis de ambiente
├── document.pdf             # Arquivo PDF para ingestão
├── src/
│   ├── ingest.py            # Script de ingestão do PDF no banco vetorial
│   ├── search.py            # Busca vetorial + chamada ao LLM
│   ├── chat.py              # CLI interativo (ponto de entrada)
│   ├── info.py              # Cabeçalho do menu do CLI
│   └── loading.py           # Spinner de carregamento
└── README.md
```

---

## ⚙️ Pré-requisitos

- Python 3.11 ou superior
- Docker e Docker Compose instalados
- Conta Google com acesso à [Google AI Studio](https://aistudio.google.com/) para obter uma API Key

---

## 🚀 Execução

### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd mba-ia-desafio-ingestao-busca
```

### 2. Crie e ative o ambiente virtual

```bash
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Copie o arquivo de exemplo e preencha com suas chaves:

```bash
cp .env.example .env
```

Edite o `.env` com seus valores:

```env
GOOGLE_API_KEY=sua_chave_aqui
GOOGLE_EMBEDDING_MODEL=gemini-embedding-2
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/rag
PG_VECTOR_COLLECTION_NAME=faturamento
PDF_PATH=/caminho/absoluto/para/document.pdf
```

> **Como obter a `GOOGLE_API_KEY`:** Acesse [Google AI Studio](https://aistudio.google.com/), clique em **Get API Key** e crie uma chave gratuita.

### 5. Suba o banco de dados

```bash
docker compose up -d
```

Aguarde ~10 segundos para o PostgreSQL inicializar completamente.

### 6. Ingira o PDF no banco vetorial

```bash
python src/ingest.py
```

Este script:
- Lê o `document.pdf`
- Divide o conteúdo em chunks de 1000 caracteres (overlap de 150)
- Gera embeddings via Google Gemini
- Salva os vetores no PostgreSQL

### 7. Inicie o chat

```bash
python src/chat.py
```

---

## 💬 Exemplo de uso

```
╔══════════════════════════════════════════════╗
║        🔍 Chat RAG — Consulta de PDFs        ║
║       MBA Engenharia de Software com IA      ║
╠══════════════════════════════════════════════╣
║  Comandos:                                   ║
║    'sair'  → encerra o programa              ║
╚══════════════════════════════════════════════╝

PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
⠹ Buscando resposta...
RESPOSTA: O faturamento da Empresa SuperTechIABrazil é de R$ 10.000.000,00.
----------------------------------------------

PERGUNTA: Quantos clientes temos em 2024?
⠸ Buscando resposta...
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
----------------------------------------------

PERGUNTA: sair
Encerrando. Até mais!
```

---

## 🔄 Reiniciando o banco (limpeza total)

Para apagar todos os dados e re-ingerir o PDF do zero:

```bash
# Para os containers e remove o volume de dados
docker compose down -v

# Sobe o banco novamente
docker compose up -d

# Re-ingere o PDF
python src/ingest.py
```

---

## 📌 Observações

- O sistema responde **somente** com base no conteúdo do PDF. Perguntas fora do contexto recebem a resposta: _"Não tenho informações necessárias para responder sua pergunta."_
- A busca utiliza similaridade vetorial (`k=10` resultados mais relevantes).
- O modelo LLM utilizado é o `gemini-2.5-flash-lite` com `temperature=0.1` para respostas mais precisas.