# 📄 Pergunte ao PDF: RAG com citação de páginas

Envie um PDF (um manual, um contrato, uma apostila) e faça perguntas em português. O sistema **encontra os trechos certos do documento** e o modelo de linguagem (Claude) responde **usando só esses trechos e citando a página**.

Isso é **RAG** (*Retrieval-Augmented Generation*, geração aumentada por recuperação). É a técnica usada em chatbots de suporte e em assistentes que respondem sobre documentos da empresa sem inventar.

## Como funciona

```mermaid
flowchart LR
    P[PDF] --> L[Ler páginas] --> D[Dividir em trechos] --> V[Transformar em vetores] --> I[(Índice)]
    Q[Pergunta] --> VQ[Vetor da pergunta] --> B{Busca por similaridade}
    I --> B --> T[4 trechos mais parecidos] --> M[Claude responde só com eles] --> R[Resposta + páginas]
```

1. **Leitura:** extrai o texto de cada página (`pypdf`).
2. **Divisão (*chunking*):** quebra o texto em trechos de ~700 caracteres, com **sobreposição** de 120, para uma ideia que fica na divisa entre dois trechos não se perder.
3. **Vetores:** cada trecho vira um vetor de números. Há dois modos:
   - **Embeddings semânticos** (`sentence-transformers`, modelo MiniLM multilíngue): entende que "pagamento" e "Pix" têm a ver. É usado quando a biblioteca está instalada.
   - **TF-IDF** (`scikit-learn`): leve e sem download, baseado nas palavras. É o modo padrão quando não há embeddings.
4. **Busca:** calcula a **similaridade de cosseno** entre a pergunta e todos os trechos e pega os 4 mais parecidos.
5. **Resposta:** o prompt manda o modelo responder **apenas** com base nesses trechos, citar `[p. X]` e dizer que não sabe quando a resposta não está no documento. Isso reduz as alucinações.

## Exemplo

O repositório traz um **manual de um sistema de pedidos fictício** (`data/manual_exemplo.pdf`, gerado por `scripts/gerar_pdf_exemplo.py`).

> **Pergunta:** o que fazer se o pedido não imprimir?
> **Resposta:** Confira papel, energia e cabo; veja se o aplicativo de impressão está aberto; em impressora de rede, confirme se o IP mudou; e imprima uma página de teste [p. 4].

## Como rodar

```bash
pip install -r requirements.txt
pip install sentence-transformers   # opcional: busca semântica
export ANTHROPIC_API_KEY="sua_chave"

streamlit run app.py
pytest
```

## Testes

Os testes não gastam API (usam um modelo falso) e verificam:
- a leitura de todas as páginas e a divisão com sobreposição;
- que a busca acha a **página certa** para perguntas sobre impressão, domínio e pagamento;
- que o prompt leva os trechos e as páginas.

## Estrutura

```
├── app.py                       # interface web (Streamlit)
├── data/manual_exemplo.pdf      # PDF de exemplo (fictício)
├── scripts/gerar_pdf_exemplo.py
├── src/rag/
│   ├── documento.py             # leitura e chunking
│   ├── busca.py                 # vetores + similaridade de cosseno
│   └── resposta.py              # prompt e chamada ao modelo
└── tests/test_rag.py
```

## Próximos passos

- Banco vetorial (Chroma ou pgvector) para muitos documentos
- Avaliar a qualidade das respostas com um conjunto de perguntas e respostas esperadas
- Busca híbrida (palavras-chave + embeddings)

---
Feito por **Lara Guerra** · [Portfólio](https://laraguerrav.github.io) · [LinkedIn](https://linkedin.com/in/laraguerra)
