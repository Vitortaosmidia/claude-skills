# Ligar o cal.com no n8n (Parte 6)

O n8n é o "carteiro": ele recebe o aviso do cal.com e toca a campainha (API) da rotina.

A pessoa **não precisa montar nada na mão** — ela cola um fluxo pronto. Assuma que ela **não
tem** nenhum conector do n8n ligado ao Claude; tudo aqui é ela fazendo na tela do n8n.

> Entregue cada **Passo** abaixo como um bloco único (todos os sub-itens juntos, numa mensagem
> só). Peça confirmação apenas no fim de cada Passo.

## Passo 1 — Criar o fluxo e colar o JSON

Mande assim:

> 1. Abra o n8n e crie um novo fluxo (**New Workflow**). Dê o nome que quiser, ex.: "Inbound".
> 2. Com o fluxo aberto e vazio, **clique na tela e cole (Ctrl+V / Cmd+V)** o texto abaixo. O
>    n8n vai criar os 2 blocos sozinho e já ligados.

E cole este JSON num bloco de código:

```json
{
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "inbound-calcom",
        "responseMode": "lastNode",
        "options": {}
      },
      "name": "Webhook cal.com",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 2.1,
      "position": [280, 300]
    },
    {
      "parameters": {
        "method": "POST",
        "url": "COLE_AQUI_A_URL_DO_GATILHO_DE_API",
        "sendHeaders": true,
        "headerParameters": {
          "parameters": [
            { "name": "Authorization", "value": "Bearer COLE_AQUI_O_TOKEN_DA_ROTINA" },
            { "name": "anthropic-beta", "value": "experimental-cc-routine-2026-04-01" },
            { "name": "anthropic-version", "value": "2023-06-01" }
          ]
        },
        "sendBody": true,
        "contentType": "json",
        "specifyBody": "keypair",
        "bodyParameters": {
          "parameters": [
            { "name": "text", "value": "={{ JSON.stringify($json.body) }}" }
          ]
        },
        "options": {}
      },
      "name": "Disparar rotina",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.4,
      "position": [560, 300]
    }
  ],
  "connections": {
    "Webhook cal.com": {
      "main": [[{ "node": "Disparar rotina", "type": "main", "index": 0 }]]
    }
  },
  "pinData": {}
}
```

## Passo 2 — Preencher os 2 campos e ativar

> 1. Clique no bloco **"Disparar rotina"**.
> 2. No campo **URL**, apague `COLE_AQUI_A_URL_DO_GATILHO_DE_API` e cole a **URL do gatilho de
>    API** da sua rotina (aquela que você copiou quando gerou o token; ela termina com `/fire`).
> 3. Ainda nesse bloco, nos cabeçalhos (Headers), na linha `Authorization`, troque
>    `COLE_AQUI_O_TOKEN_DA_ROTINA` pelo seu token. **Mantenha a palavra `Bearer ` na frente.**
> 4. Salve o fluxo e **ative** (o botão liga/desliga no canto superior direito). Sem ativar, o
>    endereço não funciona.
> 5. Clique no bloco **"Webhook cal.com"** e copie a **Production URL** que aparece (algo como
>    `https://SEU-N8N/webhook/inbound-calcom`). Me mande essa URL.

## Passo 3 — O evento no cal.com (a página onde a pessoa marca)

Explique o porquê em uma linha: "a automação só funciona se o formulário do agendamento
perguntar o telefone, a empresa e o cargo — é daí que sai o WhatsApp e a busca do LinkedIn."

Mande em bloco único:

> **Se você já tem um evento (página de agendamento), pule a criação e vá direto pro item 2.**
>
> **1. Criar o evento** (só se você ainda não tiver):
> - No cal.com, vá em **Event Types** (Tipos de Evento) → **+ New**.
> - Dê um título (ex.: "Bate Papo"), escolha a duração (ex.: 30 ou 45 min) e crie.
>
> **2. Ajustar as perguntas do formulário** (isso é obrigatório, mesmo se o evento já existia):
> - Abra o evento → aba **Advanced** (Avançado) → seção **Booking questions** (Perguntas do
>   agendamento).
> - **Nome** e **Email** já vêm ativos — deixe assim.
> - Ative o campo de **telefone do participante** (Attendee Phone Number) e marque como
>   **obrigatório**. Se quiser, renomeie o rótulo para "WhatsApp". *Sem esse campo a automação
>   não tem pra onde mandar a mensagem.*
> - Clique em **Add a question** (Adicionar pergunta) e crie duas perguntas de **texto curto**,
>   ambas **obrigatórias**, com estes nomes exatos:
>   - `{{NOME_CAMPO_EMPRESA}}`
>   - `{{NOME_CAMPO_CARGO}}`
> - Salve o evento.

> **Importante para você (assistente):** troque `{{NOME_CAMPO_EMPRESA}}` e
> `{{NOME_CAMPO_CARGO}}` pelos nomes que a pessoa deu na pergunta 10 da entrevista (padrão:
> **Empresa** e **Cargo**). Eles precisam ser **idênticos** aos que você colocou no prompt da
> rotina — é assim que a rotina acha esses dados. Se a pessoa mudar de ideia sobre os nomes
> agora, ajuste o prompt dela também.

## Passo 4 — Criar o webhook no cal.com

> 1. No cal.com: **Settings → Developer → Webhooks → + New**.
> 2. Em **URL do assinante (Subscriber URL)**, cole a Production URL do n8n (a do Passo 2).
> 3. Em **Gatilhos de eventos**, marque **Booking Created** (Reserva Criada).
> 4. Ative (**Enable Webhook**) e salve.

Pronto: quando alguém marcar uma reunião, o cal.com avisa o n8n, que toca a campainha da
rotina, que faz todo o trabalho. Volte ao SKILL.md e faça a Parte 7 (teste).

## Segurança (opcional, mas recomendado)

Esse endereço do n8n não confere assinatura — quem souber a URL consegue disparar a rotina. O
jeito mais simples de proteger é usar um **caminho difícil de adivinhar**: no bloco
"Webhook cal.com", troque o campo **Path** de `inbound-calcom` para algo único, ex.:
`inbound-calcom-9f3k2x7a`. Aí salve, ative de novo, copie a nova Production URL e atualize no
cal.com. Só o cal.com dela vai conhecer essa URL.
