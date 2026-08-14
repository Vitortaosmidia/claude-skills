# Conectar Apify e Airtable (Parte 1)

Regra de ouro desta parte: **teste primeiro, sem avisar. Só peça algo se o teste falhar. E se
precisar pedir, mande o bloco inteiro de uma vez.**

> "Conectar" = dar permissão pro Claude usar esse programa. O conector precisa estar no
> **claude.ai** (Settings → Connectors), não só no computador — senão a rotina na nuvem não
> enxerga.

> **Atenção com a Apify:** no diretório de conectores existe uma "extensão" da Apify que só
> funciona no **Claude para Desktop** (roda no computador da pessoa). Essa **não serve**, porque
> a rotina roda na nuvem e não enxerga o computador dela. A Apify tem que ser adicionada como
> **conector remoto (por URL)**, como está no passo 2A.

## 2A — Apify (o robô que lê o LinkedIn)

**Primeiro, teste você mesmo (só leitura, não gasta nada):** procure as ferramentas da Apify
(o nome tem "apify") e chame uma de **consulta** de Actor (ex.: `fetch-actor-details`) nos dois
Actors `harvestapi/linkedin-profile-scraper` e `harvestapi/linkedin-company`.

- **Se os dois responderem** → diga "Apify já está conectada, seguindo." e vá pra 2B. Não peça
  nada.
- **Se não achar as ferramentas** → mande este bloco inteiro, de uma vez:

  > A Apify ainda não está conectada. Faça isto (me avise quando terminar tudo):
  > 1. Crie uma conta em **apify.com** (tem plano grátis).
  > 2. No **claude.ai**: **Settings → Connectors** → **Adicionar conector personalizado**
  >    (Add custom connector).
  > 3. Cole exatamente esta URL:
  >    ```
  >    https://mcp.apify.com?tools=actors,docs,harvestapi/linkedin-profile-scraper,harvestapi/linkedin-company
  >    ```
  > 4. Clique em conectar. Vai abrir o navegador pedindo pra você entrar na sua conta da Apify
  >    e autorizar. Autorize.
  >
  > Não precisa copiar nenhuma chave — o login no navegador já resolve.
  >
  > **Não instale** a "extensão" da Apify do diretório: aquela só funciona no Claude para
  > Desktop e a sua automação roda na nuvem.

  Quando a pessoa avisar, **teste de novo**. Se ainda falhar, diga em uma linha o que
  provavelmente está errado (a URL foi colada inteira, com o `?tools=...`? a autorização no
  navegador foi concluída?) e mande ver o vídeo do Arthur.

## 2B — Airtable (a planilha do CRM)

**Primeiro, teste:** chame a ferramenta que lista os workspaces (`list_workspaces`).

- **Se voltar a lista** → "Airtable já está conectado, seguindo." e vá pra Parte 3.
- **Se falhar** → mande este bloco de uma vez:

  > O Airtable ainda não está conectado. Faça isto (me avise quando terminar):
  > 1. Crie uma conta em **airtable.com** (grátis).
  > 2. No **claude.ai**: **Settings → Connectors** → adicione o conector **"Airtable"** e
  >    autorize o acesso à conta.

  Quando avisar, teste de novo. Se falhar, mande revisar a conexão e o vídeo do Arthur.
