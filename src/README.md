# 🤖 Enterprise RAG Agent

Este projeto é uma implementação robusta de um Agente de **Retrieval-Augmented Generation (RAG)** focado em ambientes corporativos. Ele combina dados não estruturados (PDFs) com dados estruturados (SQL/DuckDB) utilizando uma arquitetura de busca híbrida.

## 🚀 Funcionalidades

- **Busca Híbrida (Hybrid Search):** Combina busca vetorial (ChromaDB) com busca por palavras-chave (BM25) para máxima precisão.
- **Pipeline ETL Multi-Fonte:** - Ingestão de documentos PDF (Manuais, Contratos).
  - Ingestão de dados relacionais simulados via DuckDB (Tabela de Produtos).
- **Memória Conversacional:** O agente lembra do contexto das perguntas anteriores.
- **Arquitetura Modular:** Separação clara entre Ingestão, Motor de RAG e Execução.
- **Prevenção de Alucinação:** O modelo é instruído a responder estritamente com base no contexto fornecido.

## 🛠️ Stack Tecnológica

- **Linguagem:** Python 3.10+
- **Orquestração:** LangChain
- **LLM & Embeddings:** OpenAI (GPT-4o-mini, text-embedding-3-small)
- **Vector Store:** ChromaDB
- **Banco SQL (Simulado):** DuckDB
- **Processamento de PDF:** Unstructured / PyPDF

## 📂 Estrutura do Projeto