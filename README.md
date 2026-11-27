# FinBot

Assistente educacional para aprender conceitos sobre investimentos no Brasil. Este projeto está sendo desenvolvido passo a passo como parte das aulas.

## Etapa atual

Na Aula 5, o FinBot ganhou RAG (Retrieval-Augmented Generation): ele busca respostas em documentos (textos sobre investimentos e PDFs oficiais da B3) e cita a fonte entre colchetes, como [tesouro_direto.md]. A busca é uma ferramenta do agente (`buscar_documentos`): o próprio agente decide quando consultar os documentos. Os documentos são quebrados em pedaços, vetorizados com TF-IDF e guardados na coleção `chunks` do MongoDB Atlas. As ferramentas de mercado da Aula 4 (Banco Central e brapi) continuam funcionando.

## Requisitos

- Python 3.12 (ou superior, se as bibliotecas forem compatíveis)
- Uma chave de API da Groq

## Como configurar

Abra o projeto no VS Code e, no terminal integrado, confirme que está na pasta principal `finbot`. Execute, um de cada vez:

```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
pip install -r requirements-dev.txt
cp .env.example .env
```

Depois, abra o arquivo `.env` no VS Code e preencha `GROQ_API_KEY` com sua chave da Groq. Não compartilhe essa chave e não a coloque neste README.

## Como executar

Com o ambiente virtual ativado e o `.env` configurado:

```bash
python -m scripts.chat_terminal
```

Digite `sair` para encerrar a conversa.

## Como executar os testes

```bash
pytest -v
```

## Segurança

O arquivo `.env` contém chaves privadas e não deve ser enviado ao GitHub. O arquivo `.env.example` contém apenas o modelo das configurações e pode ser publicado.

## Links do projeto

- **GitHub:** https://github.com/GiuCaroline/finbot
- **API no Render:** https://finbot-api-ymgp.onrender.com
  - Documentação da API: https://finbot-api-ymgp.onrender.com/docs
  - Teste de funcionamento: https://finbot-api-ymgp.onrender.com/saude
- **Chat no Streamlit:** https://finbot-3jr4mke47rztyjwha9egw5.streamlit.app

> A API está no plano gratuito do Render: se ficar parada, o primeiro acesso pode levar cerca de 1 minuto para responder.

## Ferramentas do FinBot

| Ferramenta | O que consulta | Fonte |
|---|---|---|
| `indicadores_economicos` | Selic, CDI e IPCA | Banco Central (SGS) |
| `cotacao_acao` | Cotação de uma ação da B3 | brapi.dev |
| `indicadores_fii` | Indicadores de um FII | brapi.dev |
| `tesouro_direto` | Taxa e preço de um título do Tesouro | brapi.dev |

Para testar as ferramentas sem o LLM: `python -m app.tools.mercado`

## Documentos do RAG

A pasta `documentos/` guarda a base de conhecimento do FinBot:

| Arquivo | Assunto |
|---|---|
| `renda_fixa_cdi.md` | Renda fixa, Selic, CDI, CDB, LCI, LCA e FGC |
| `tesouro_direto.md` | Tipos de títulos, marcação a mercado e custos |
| `fundos_imobiliarios.md` | FIIs, indicadores e rendimentos |
| `acoes_b3.md` | Ações, B3, dividendos e impostos |
| `impostos_investimentos.md` | Tabela regressiva, IOF, come-cotas e isenções |
| `guia_facil_b3.pdf` | Guia FÁCIL da B3 (documento oficial) |
| `manual_negociacao_b3.pdf` | Manual de negociação da B3 (documento oficial) |

Para indexar os documentos no MongoDB: `python -m scripts.indexar`

Sempre que adicionar ou mudar um documento, é preciso indexar de novo.

## Próximas etapas

Este projeto será ampliado nas aulas seguintes. O link do aplicativo publicado será acrescentado aqui quando ele estiver disponível.