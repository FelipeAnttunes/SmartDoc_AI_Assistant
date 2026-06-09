# SmartDoc AI Assistant

Assistente conversacional com IA generativa capaz de analisar documentos PDF e imagens, utilizando LangChain, LangGraph e GPT-4o com memória conversacional e streaming em tempo real.

Projeto desenvolvido como parte dos estudos práticos em LLMs e engenharia de aplicações com IA.

---

## Funcionalidades

* Respostas em streaming (token por token)
* Memória conversacional com LangGraph MemorySaver
* Análise de documentos PDF
* Análise de imagens com GPT-4o Vision
* Contexto dinâmico baseado no arquivo carregado
* Arquitetura baseada em grafos utilizando LangGraph
* Interface web construída com Streamlit

---

## Stack Técnica

| Camada               | Tecnologia            |
| -------------------- | --------------------- |
| Interface            | Streamlit             |
| Orquestração         | LangGraph             |
| Framework LLM        | LangChain             |
| Modelo               | OpenAI GPT-4o-mini    |
| Memória              | LangGraph MemorySaver |
| Processamento de PDF | PyMuPDF               |
| Visão Computacional  | GPT-4o Vision         |
| Linguagem            | Python                |

---

## Arquitetura

Fluxo simplificado da aplicação:

```text
Usuário
    ↓
Streamlit
    ↓
LangGraph (StateGraph)
    ↓
MemorySaver
    ↓
System Prompt Dinâmico
    ↓
GPT-4o-mini
    ↓
Resposta em Streaming
```

---

## Conceitos Demonstrados

* Streaming de respostas
* Persistência de estado com MemorySaver
* StateGraph e reducer `add_messages`
* Prompt dinâmico baseado em contexto
* Processamento multimodal (texto + imagem)
* Upload e análise de PDFs
* GPT-4o Vision
* Session State do Streamlit

---

## Estrutura do Projeto

```text
SmartDoc_AI_Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
└── src/
    ├── graph/
    │   └── graph_builder.py
    │
    ├── llm/
    │   └── model.py
    │
    ├── loaders/
    │   ├── pdf_loader.py
    │   └── image_loader.py
    │
    ├── memory/
    │   └── memory.py
    │
    └── states/
        └── state.py
```

---

## Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/smartdoc-ai-assistant.git

cd smartdoc-ai-assistant
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure a variável de ambiente

Crie um arquivo `.env`:

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
```

### 4. Execute a aplicação

```bash
streamlit run app.py
```

---

## Recursos Implementados

✅ Streaming em tempo real

✅ Memória conversacional

✅ Upload de PDFs

✅ Análise de imagens

✅ GPT-4o Vision

✅ Contexto dinâmico por arquivo

✅ Arquitetura baseada em LangGraph

✅ Troca dinâmica de documentos

✅ Processamento multimodal (texto + imagem)

✅ Session State com Streamlit

---

## Próximos Passos

* [ ] Adicionar memória de longo prazo
* [ ] Implementar RAG com ChromaDB ou FAISS
* [ ] Adicionar embeddings para busca semântica
* [ ] Integrar ferramentas (Tools)
* [ ] Construir agentes com LangGraph
* [ ] Adicionar observabilidade com LangSmith
* [ ] Criar versão com Docker
* [ ] Realizar deploy em Streamlit Cloud

---

## Objetivo do Projeto

Este projeto foi desenvolvido para aprofundar conhecimentos em:

- LLMs
- LangChain e LangGraph
- Engenharia de Prompt
- Memória Conversacional
- Streaming de Respostas
- Processamento Multimodal (PDF e Imagens)
- Engenharia de Estado com LangGraph
- Arquitetura de Aplicações com IA
- Desenvolvimento de Assistentes Conversacionais
---

## Autor

**Luiz Felipe Antunes**
---

Desenvolvido utilizando Python, LangChain, LangGraph e OpenAI.
