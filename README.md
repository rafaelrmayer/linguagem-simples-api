# API de Linguagem Simples v0.1

API independente em FastAPI para adaptar textos em português do Brasil e transformar instruções em passos.

## Rodar localmente

Requer Python 3.10 ou posterior.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
MODO_DEMO=1 uvicorn app:app
```

Abra http://127.0.0.1:8000/docs. O modo demo aceita textos próprios e usa regras de vocabulário e de identificação de ações. O exemplo abaixo tem uma resposta preparada. Ele funciona sem chave e sem enviar texto para um provedor.

| Endpoint | Entrada | Saída |
|---|---|---|
| GET /health | — | Status do processo e modo selecionado |
| POST /v1/simplificar | `texto` e `explicar_termos` opcional | `texto_simples` e `termos` |
| POST /v1/dividir-tarefa | `texto` | `passos`, `primeiro_passo` e `informacoes_faltantes` |

Você pode usar este exemplo nos dois endpoints.

```json
{"texto":"Envie o formulário assinado e o comprovante até sexta-feira, às 17h."}
```

## Ativar o modelo

Inicie sem `MODO_DEMO=1`, com `OPENAI_API_KEY` e `OPENAI_MODEL` definidos no ambiente. Escolha um modelo compatível com Structured Outputs na Responses API. Mantenha a chave no servidor.

A aplicação não grava entradas nem respostas. No modo OpenAI, os textos são enviados ao provedor. Use somente exemplos fictícios no protótipo, sem dados de crianças ou familiares. O modelo é instruído a preservar prazos, valores e condições. A validação do JSON verifica a estrutura da saída, e a fidelidade ao texto precisa ser avaliada com casos de teste. Antes de expor a API na internet, configure autenticação e limites de uso.

Na validação com usuários, peça para a pessoa dizer o que precisa fazer, até quando e por onde começar depois de ler a versão adaptada.

## Sobre o projeto

API de linguagem simples que ajuda a pessoa a entender o que precisa fazer e por onde começar.
