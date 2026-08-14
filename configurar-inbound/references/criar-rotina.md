# Criar a rotina na nuvem (Parte 5)

Regra desta parte: **faça o máximo você mesmo.** Você consegue criar a rotina inteira, já com o
prompt dentro. Não faça a pessoa montar isso na mão.

O que **você consegue** fazer: criar a rotina, colocar o prompt, escolher o modelo e o ambiente.
O que **só a pessoa consegue** fazer (são telas do site): gerar o token do gatilho de API, pôr
as variáveis do Evolution no ambiente e liberar o domínio do Evolution na rede.

Explique antes: "A rotina é o robô rodando na nuvem da Anthropic. Eu já vou criar ela pra você
com o prompt dentro; depois sobram 3 ajustes que só você consegue fazer na tela."

## Passo 1 — Você cria a rotina (automático)

1. Carregue a ferramenta: `ToolSearch` com `select:RemoteTrigger`.
2. **Chame `RemoteTrigger` com `action: "list"` antes de qualquer coisa.** Duas informações
   saem daí:
   - **Já existe uma rotina de inbound?** (nome tipo "Inbound - Leads"). Se sim, **não crie
     outra** — pergunte: "vi que você já tem essa rotina; quer que eu atualize o prompt dela?"
     Se a pessoa quiser, use `action: "update"` com o `trigger_id` dela, repetindo o mesmo corpo
     do create (a API substitui a configuração inteira, então mande todos os campos) e troque só
     o prompt. Isso evita rotina duplicada e é como você entrega melhorias no prompt depois.
   - **O `environment_id`**: pegue de `job_config.ccr.environment_id` de qualquer rotina
     existente e reuse.
3. **Se a lista veio vazia**, descubra o `environment_id` usando a skill `schedule` (ela mostra
   ou cria o ambiente **Default**) e pegue o `id` dele. Se mesmo assim não conseguir, vá para o
   **Passo 1B**.
4. Gere os dois valores que o create exige, pelo terminal:
   ```bash
   uuidgen | tr '[:upper:]' '[:lower:]'
   date -u -v+1y +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || date -u -d "+1 year" +%Y-%m-%dT%H:%M:%SZ
   ```
   (A API exige um agendamento; a gente usa uma data bem distante porque quem vai disparar de
   verdade é o gatilho de API. A pessoa pode apagar esse agendamento depois, no Passo 2.)
5. Crie com `RemoteTrigger`, `action: "create"`, usando este corpo — trocando
   `<PROMPT_GERADO>` pelo prompt inteiro da Parte 4, `<ENVIRONMENT_ID>`, `<UUID>` e `<DATA>`:

   ```json
   {
     "name": "Inbound - Leads",
     "run_once_at": "<DATA>",
     "enabled": true,
     "job_config": {
       "ccr": {
         "environment_id": "<ENVIRONMENT_ID>",
         "session_context": {
           "model": "claude-sonnet-5",
           "allowed_tools": ["Bash", "Read", "WebSearch", "WebFetch"]
         },
         "events": [
           {
             "data": {
               "uuid": "<UUID>",
               "session_id": "",
               "type": "user",
               "parent_tool_use_id": null,
               "message": { "content": "<PROMPT_GERADO>", "role": "user" }
             }
           }
         ]
       }
     }
   }
   ```

   Os conectores (Apify e Airtable) entram sozinhos — são os conectores da conta dela.
5. Guarde o **id da rotina** (`trig_...`) que voltar. Diga pra pessoa: "criei sua rotina com o
   prompt dentro" e mande o link `https://claude.ai/code/routines`.

> Se o create falhar, leia a mensagem de erro, conserte o que der (ex.: data no passado,
> `environment_id` errado) e tente de novo. Só caia pro Passo 1B se não houver jeito.

## Passo 1B — Fallback: a pessoa cria na mão

Só use se o Passo 1 não deu certo. Mande em bloco único:

> 1. Vá em **claude.ai/code/routines** → **New routine**.
> 2. Nome: **Inbound - Leads**.
> 3. No campo de instruções (Instructions), **cole o prompt que eu te passei**.
> 4. **Repositório: nenhum** (deixe em branco).
> 5. Em **Connectors**, deixe ligados só **Apify** e **Airtable**.
> 6. Escolha o ambiente (normalmente **Default**) e salve.

## Passo 2 — Os 3 ajustes que só a pessoa faz (bloco único)

Mande tudo de uma vez:

> Abra sua rotina em **claude.ai/code/routines** e faça estes 3 ajustes:
>
> **a) As chaves do WhatsApp.** Nas configurações do **ambiente** da rotina, em *Environment
> variables*, crie três variáveis (cole os valores do seu Evolution; eu não preciso vê-los):
> - `EVOLUTION_API_URL`
> - `EVOLUTION_API_KEY`
> - `EVOLUTION_INSTANCE`
>
> **b) Liberar seu servidor de WhatsApp.** Ainda no ambiente, em *Network access*, mude para
> **Custom** e adicione o domínio do seu Evolution (o endereço do `EVOLUTION_API_URL`, ex.:
> `evolution.seudominio.com`). Por padrão a rotina só acessa sites conhecidos.
>
> **c) Ligar o gatilho de API.** Edite a rotina (ícone de lápis) → em *Select a trigger* →
> **Add another trigger** → **API** → salve → clique em **Generate token**. **Copie a URL e o
> token na hora** (o token só aparece uma vez). Você vai usar os dois no n8n.
> Aproveite e apague o agendamento (*schedule*) que ficou lá — quem dispara é a API.
>
> Me avise quando terminar os três.

Se a pessoa travar em alguma dessas telas, mande ver o vídeo do Arthur. Depois siga para a
Parte 6 lendo `references/n8n-e-calcom.md`.
