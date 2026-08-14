# Lead Magnet no linkedin-writer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Estender a skill `linkedin-writer` pra cobrir o ciclo completo de lead magnet (ideação → estrutura do material → copy → registro no Calendário de conteúdo), sem quebrar o fluxo existente pra quem já chega com material pronto.

**Architecture:** Skill de conteúdo (prompt markdown), sem código executável. Dois arquivos de referência novos (`lead-magnet-formatos.md`, `lead-magnet-estrutura.md`), uma extensão de `hook-templates.md`, e edições em `SKILL.md` que adicionam um Step -1 (opcional, antes do Step 0 existente) e um Step 6 (opcional, depois do Step 5 existente), mais um branch condicional dentro do Step 3 existente. Não existe suíte de testes automatizada — verificação é leitura humana/agente do resultado contra os critérios do spec, e um dry-run com exemplo fictício.

**Tech Stack:** Markdown puro. Step 6 usa as tools MCP `mcp__notion__API-retrieve-a-database`, `mcp__notion__API-post-page` e `mcp__notion__API-patch-block-children` (já disponíveis no ambiente).

## Global Constraints

- Nunca inventar número, estatística ou resultado que o Vitor não confirmou como real (regra já vigente em `voice-personality.md` e `hook-templates.md`, vale igual pra todo conteúdo novo).
- Nunca usar travessão (—) em nenhum texto gerado por esta skill (regra já vigente em `SKILL.md` "O que NUNCA fazer").
- Todo novo trecho de `SKILL.md` deve seguir o padrão já existente no arquivo: `**Antes deste step, leia:**` antes de instruir leitura de reference, `**Aguarde a escolha do Vitor antes de seguir.**` sempre que o step apresenta opções pro Vitor escolher.
- Nenhum valor de propriedade Notion (`Status`, `Canal`) pode ser hardcoded no SKILL.md — sempre consultado ao vivo via `API-retrieve-a-database` antes de criar a página (spec, seção Step 6, item 1).
- Arquivo de referência `hook-templates.md` já numera hooks de lead magnet como `1.1` a `1.6` — os novos entram como `1.7`, `1.8`, `1.9`, mesmo formato (Por que funciona / Template / Exemplo).

---

### Task 1: Reference — Formatos de Lead Magnet

**Files:**
- Create: `linkedin-writer/references/lead-magnet-formatos.md`

**Interfaces:**
- Produces: um arquivo de referência com 5 categorias de formato (escrito, visual, vídeo/áudio, interativo, vivo), cada categoria com lista de tipos e uma coluna "quando usar". Consumido pelo Step -1 (Task 4) pra sugerir formato.

- [ ] **Step 1: Escrever o arquivo**

Criar `linkedin-writer/references/lead-magnet-formatos.md` com este conteúdo exato:

```markdown
# Formatos de Lead Magnet

Referência de formatos possíveis pro material que se entrega em troca do comentário.
Usado no Step -1 (Ideação) do `SKILL.md`, depois de já ter o problema definido —
a pergunta aqui é *como entregar* a solução daquele problema.

Nenhum formato é superior aos outros. O critério de escolha é: qual formato entrega o
mesmo valor com menos esforço de produção pro Vitor, e que ele tem mais facilidade de
produzir (ex: mais fácil gravar vídeo do que escrever um guia longo, ou vice-versa).

---

## 1. Escritos

| Tipo | Quando usar | Onde entregar |
|---|---|---|
| Guia / playbook | Processo com várias etapas que o leitor precisa seguir em ordem | Página Notion, PDF |
| Checklist | Lista de verificação rápida, sem muita explicação por item | Página Notion, planilha |
| E-book / relatório / white paper | Conteúdo mais denso, com dados e análise | PDF, página Notion |
| Estudo de caso escrito | Resultado real documentado com o "como" por trás | Página Notion |
| Script / modelo de mensagem | Texto pronto pra copiar e adaptar (email, DM, proposta) | Página Notion, Word |
| Lista de recursos / ferramentas | Curadoria comentada de ferramentas ou fontes | Página Notion |
| Auditoria / template de diagnóstico | Framework de avaliação que o leitor aplica no próprio negócio | Planilha, página Notion |

## 2. Visuais

| Tipo | Quando usar | Onde entregar |
|---|---|---|
| Infográfico (one-pager) | Um conceito ou framework que cabe numa imagem só | PDF, imagem |
| Apresentação / roadmap | Sequência de decisões ou fases | PDF, Google Slides |
| Template de design | Modelo pronto pra clonar (Figma, Canva) | Link Figma/Canva |
| Fluxograma / workflow | Processo com decisões e ramificações | Imagem, PDF, Miro |

## 3. Vídeo e Áudio

| Tipo | Quando usar | Onde entregar |
|---|---|---|
| Mini-curso / webinar gravado | Assunto que precisa de várias aulas curtas | Página Notion com vídeos embutidos |
| Tutorial / passo a passo em vídeo | Processo mais fácil de mostrar fazendo do que escrevendo | Vídeo direto, YouTube não listado |
| Vídeo de estudo de caso | Resultado real explicado com contexto | Vídeo direto |
| Entrevista | Conhecimento que veio de conversa com outra pessoa (atribuir a autoria) | Vídeo, podcast |
| Podcast / workshop em áudio | Conteúdo mais longo, formato de escuta passiva | Áudio direto |

## 4. Interativos

| Tipo | Quando usar | Onde entregar |
|---|---|---|
| Quiz / avaliação | Leitor descobre algo sobre a própria situação respondendo perguntas | Tally, Typeform |
| Calculadora | Resultado numérico que depende de inputs do leitor | Planilha, mini web app |
| Scorecard | Pontuação/nota que o leitor calcula pra se autoavaliar | Planilha, Tally |
| Planilha ou PDF preenchível | Leitor precisa preencher com os próprios dados | Planilha, PDF |
| Site ou app simples | Recurso interativo construído rápido (vibe coding) | Link direto pro app |

## 5. Vivos

| Tipo | Quando usar | Onde entregar |
|---|---|---|
| Desafio / bootcamp | Compromisso de vários dias, gera engajamento sequencial | Grupo WhatsApp, comunidade |
| Webinar ao vivo | Conteúdo que se beneficia de pergunta e resposta em tempo real | Zoom, Google Meet |
| Sessão de coaching estratégico | Atendimento individual ou em pequeno grupo | Call agendada |
| Workshop / live | Ensino ao vivo com interação | Zoom, LinkedIn Live |

---

## Critério de escolha (do Step -1)

1. Qual formato resolve o problema escolhido com menos fricção pro leitor consumir?
2. Qual formato o Vitor tem mais facilidade de produzir agora?
3. Existe algo que já foi produzido (vídeo, planilha, estudo) que dá pra reaproveitar
   nesse formato, em vez de criar do zero?

Sempre perguntar ao Vitor antes de fechar o formato — a tabela acima é ponto de
partida pra sugestão, não escolha automática.
```

- [ ] **Step 2: Verificar**

Ler o arquivo de volta e confirmar que as 5 categorias e a seção de critério estão
presentes, sem trecho cortado.

- [ ] **Step 3: Commit**

```bash
cd /Users/vitor/.claude/skills
git add linkedin-writer/references/lead-magnet-formatos.md
git commit -m "linkedin-writer: add lead-magnet-formatos reference"
```

---

### Task 2: Reference — Estrutura do Material

**Files:**
- Create: `linkedin-writer/references/lead-magnet-estrutura.md`

**Interfaces:**
- Produces: esqueleto do material (título, blocos, CTA) usado pelo Step -1 (Task 4) e
  pelo Step 6 (Task 4) pra preencher a seção "📄 Página de Entrega" no Notion.

- [ ] **Step 1: Escrever o arquivo**

Criar `linkedin-writer/references/lead-magnet-estrutura.md` com este conteúdo exato:

```markdown
# Estrutura do Material de Lead Magnet

Esqueleto pro material que a pessoa recebe depois de comentar no post. Isso é a
estrutura do documento/recurso em si, não o texto do post que anuncia ele (isso é o
Step 5 do `SKILL.md`).

Usado no Step -1 (quando o material ainda nem existe) e no Step 6 (pra preencher a
seção "📄 Página de Entrega" da página no Notion).

**Sempre um esqueleto, nunca o conteúdo final.** Esta skill entrega a estrutura —
título de cada bloco e o que ele deve cobrir. Quem escreve o conteúdo real de cada
bloco é o Vitor, ou uma sessão à parte depois que a estrutura estiver aprovada.

---

## Os 4 blocos

### 1. Introdução (opcional, use se o material precisar de contexto pra ser consumido)

O que é o material e por que foi feito. Só inclua instrução de "como usar" se o
formato não for autoexplicativo (ex: uma planilha com abas específicas precisa de
instrução; um guia linear não precisa).

### 2. Conteúdo principal (obrigatório)

A entrega em si — o guia, a planilha, o vídeo, o que for. É o motivo da pessoa ter
comentado. Estruturar em blocos/etapas quando o material tiver mais de um passo.

### 3. Links de apoio (opcional, use se existirem)

Materiais complementares que ajudam a pessoa a absorver ou aplicar o conteúdo
principal: outra ferramenta, outro artigo, um repositório, uma automação relacionada.

### 4. Call to action (obrigatório, no mínimo 1)

Sempre termina levando a pessoa a avançar no funil, de alguma forma. Nunca deixar o
material terminar sem CTA. Padrão de 2 CTAs que já funciona pro Vitor:
1. Convite pra comunidade/conteúdo (ex: seguir, se conectar, entrar numa lista)
2. Link de agendamento ou de diagnóstico (`taosmidia.com/ia/diagnostico`, ou outro
   link de conversa 1:1, quando o material for voltado ao ICP comercial da Taos AI)

---

## Esqueleto pronto pra preencher

```
# [Título do material]

## Introdução
[o que é / por que existe — só se o formato precisar de instrução de uso]

## [Conteúdo principal — nome do bloco 1]
[conteúdo]

## [Conteúdo principal — nome do bloco 2, se houver]
[conteúdo]

## Links de apoio
- [link 1 — o que é]
- [link 2 — o que é]

## E se você quiser ir além
[CTA 1: comunidade/conteúdo]
[CTA 2: agendamento/diagnóstico]
```

Esse esqueleto é o que alimenta a seção "📄 Página de Entrega" no Step 6.
```

- [ ] **Step 2: Verificar**

Ler o arquivo de volta, confirmar que os 4 blocos e o esqueleto final estão presentes.

- [ ] **Step 3: Commit**

```bash
cd /Users/vitor/.claude/skills
git add linkedin-writer/references/lead-magnet-estrutura.md
git commit -m "linkedin-writer: add lead-magnet-estrutura reference"
```

---

### Task 3: Extender hook-templates.md com 3 hooks de lead magnet

**Files:**
- Modify: `linkedin-writer/references/hook-templates.md`

**Interfaces:**
- Consumes: nenhuma (arquivo autocontido)
- Produces: templates `1.7`, `1.8`, `1.9` na seção "1. Hooks de Lead Magnet",
  referenciados pelo Step 4 existente do `SKILL.md` (nenhuma mudança de código nesse
  step é necessária — ele já lê o arquivo inteiro).

- [ ] **Step 1: Inserir os 3 templates novos**

No arquivo `linkedin-writer/references/hook-templates.md`, localizar este trecho
exato (fim do template 1.6, início da seção 2):

```
### 1.6 Gap no Mercado

**Por que funciona:** Posiciona o conteúdo como raro e difícil de encontrar. Cria a sensação de acesso exclusivo.

**Template:**
```
A internet tá cheia de conteúdo sobre [tópico comum].
Mas quase ninguém mostra [ângulo diferente/mais avançado/mais prático].
```

---

## 2. Hooks de How-to / Técnico
```

Substituir por (adiciona 1.7, 1.8, 1.9 antes da seção 2, mantém tudo o resto igual):

```
### 1.6 Gap no Mercado

**Por que funciona:** Posiciona o conteúdo como raro e difícil de encontrar. Cria a sensação de acesso exclusivo.

**Template:**
```
A internet tá cheia de conteúdo sobre [tópico comum].
Mas quase ninguém mostra [ângulo diferente/mais avançado/mais prático].
```

---

### 1.7 Tempo Investido + Estudo

**Por que funciona:** O tempo investido é prova de esforço real, não achismo. Sinaliza que o material poupa esse mesmo tempo de quem lê.

**Template:**
```
Passei [X horas/dias] analisando como [pessoa/empresa] alcançou [resultado].
Reuni tudo num [framework/template/aula] que você pode usar hoje.
```

Só usar com tempo e resultado reais — sem número inventado.

---

### 1.8 Resultado de Grupo Específico + Mesmo Recurso

**Por que funciona:** Mostra prova de que o método já funcionou pra um grupo parecido com o leitor, e oferece exatamente o mesmo recurso, sem versão diluída.

**Template:**
```
Ajudei [grupo específico] a alcançar [resultado] usando [estratégia/ferramenta].
Agora tô disponibilizando o mesmo [recurso], de graça.
```

---

### 1.9 Tempo de Experiência + Audiência

**Por que funciona:** Estabelece autoridade pela experiência acumulada antes de entregar o material — a pessoa sente que o conteúdo vem de repetição real, não teoria.

**Template:**
```
Durante [X tempo] trabalhei com [audiência específica], pra alcançar [resultado].
Bora te mostrar o que aprendi nisso 👇
```

---

## 2. Hooks de How-to / Técnico
```

- [ ] **Step 2: Atualizar a tabela "Referência Rápida"**

Localizar este trecho exato:

```
| Tipo de Post | Hook Recomendado |
|---|---|
| Lead Magnet com processo/automação | 1.1, 1.5 |
| Lead Magnet com resultado de cliente confirmado | 1.2 |
| Lead Magnet com dor operacional | 1.3, 1.4 |
| How-to técnico (dev/builder, sem CTA Taos) | 2.1, 2.2 |
| Storytelling pessoal | 3.1, 3.2 |
| Hot take / opinião forte | 4.1, 4.2 |
```

Substituir por:

```
| Tipo de Post | Hook Recomendado |
|---|---|
| Lead Magnet com processo/automação | 1.1, 1.5 |
| Lead Magnet com resultado de cliente confirmado | 1.2, 1.8 |
| Lead Magnet com dor operacional | 1.3, 1.4 |
| Lead Magnet com estudo/análise que o Vitor fez | 1.7, 1.9 |
| How-to técnico (dev/builder, sem CTA Taos) | 2.1, 2.2 |
| Storytelling pessoal | 3.1, 3.2 |
| Hot take / opinião forte | 4.1, 4.2 |
```

- [ ] **Step 3: Verificar**

Ler o arquivo inteiro de volta. Confirmar: templates 1.1 a 1.9 presentes em ordem,
sem duplicação, seção 2 ("Hooks de How-to / Técnico") intacta logo depois de 1.9, e a
tabela "Referência Rápida" com a linha nova.

- [ ] **Step 4: Commit**

```bash
cd /Users/vitor/.claude/skills
git add linkedin-writer/references/hook-templates.md
git commit -m "linkedin-writer: add 3 lead-magnet hook templates (1.7-1.9)"
```

---

### Task 4: Wire up SKILL.md — Step -1, branch no Step 3, menção no Step 4, Step 6

**Files:**
- Modify: `linkedin-writer/SKILL.md`

**Interfaces:**
- Consumes: `references/lead-magnet-formatos.md` e `references/lead-magnet-estrutura.md`
  (Task 1, Task 2) pelos nomes de arquivo exatos; `references/hook-templates.md`
  (Task 3) sem mudança de interface, já é lido por completo no Step 4 existente.
- Consumes (Notion MCP, já disponíveis no ambiente): `mcp__notion__API-retrieve-a-database`,
  `mcp__notion__API-post-page`, `mcp__notion__API-patch-block-children`.
- Produces: fluxo com Step -1 (opcional) antes do Step 0 e Step 6 (opcional) depois do
  Step 5, mais branch condicional dentro do Step 3 existente. Nenhuma interface nova é
  consumida por tarefas fora deste plano.

- [ ] **Step 1: Adicionar as 2 referências novas na tabela "Arquivos de Referência"**

Localizar este trecho exato:

```
| `references/vitor-profile-background.md` | Background do Vitor/Taos AI, o que já foi feito, o que diferencia | Steps 3, 5 (quando ângulo pessoal for relevante) |

---

## Step 0: Captura do Material
```

Substituir por:

```
| `references/vitor-profile-background.md` | Background do Vitor/Taos AI, o que já foi feito, o que diferencia | Steps 3, 5 (quando ângulo pessoal for relevante) |
| `references/lead-magnet-formatos.md` | Os 5 tipos de formato de material (escrito, visual, vídeo/áudio, interativo, vivo) | Step -1 |
| `references/lead-magnet-estrutura.md` | Esqueleto do material que a pessoa recebe (não o post — o recurso em si) | Step -1, Step 6 |

---

## Step -1: Ideação de Lead Magnet (opcional)

Este step só roda quando o Vitor pede uma ideia de lead magnet sem ter material ainda
(ex: "preciso de uma ideia de lead magnet", "não sei que lead magnet criar essa
semana"). Se o Vitor já chegou com material, ideia ou transcript prontos, pule direto
pro Step 0 — este step não é obrigatório no fluxo.

**Antes deste step, leia:**
1. `references/icp-ideal-customer-profile.md`
2. `references/lead-magnet-formatos.md`

**1. Confirmar o ICP e a dor a atacar.** Se já estiver claro pelo pedido do Vitor, só
confirme em 1 frase. Se não, pergunte: para quem é esse lead magnet, e que tipo de
problema ele enfrenta?

**2. Sugerir de 3 a 5 problemas candidatos.** Cada problema avaliado nestes critérios:
- Pequeno e específico (não "resolver outbound", e sim "resolver a qualificação de
  leads que chegam via formulário")
- Frequente (a dor aparece com regularidade, não é evento raro)
- Doloroso (custa tempo ou dinheiro real pro ICP)
- Mal servido (pouca gente fala sobre isso, ou as soluções que existem são ruins/caras)

Apresentar cada problema com 1 frase de porquê ele atende os critérios acima.

**3. Aguardar a escolha do Vitor** entre os problemas sugeridos.

**4. Sugerir o formato.** Usando `lead-magnet-formatos.md`, sugerir 1-2 formatos que
resolvem esse problema com menos fricção pro leitor e mais facilidade de produção pro
Vitor. Perguntar qual ele prefere (ou se já tem preferência, seguir com ela).

**5. Aguardar a escolha do formato.**

**6. Propor o esqueleto do material.** Ler `references/lead-magnet-estrutura.md` e
preencher o esqueleto pra esse problema+formato específico: título e o que cada bloco
(Introdução, Conteúdo principal, Links de apoio, CTA) deve cobrir. Sem escrever o
conteúdo final de cada bloco — só a estrutura.

**Aguarde a aprovação do esqueleto antes de seguir.**

O problema escolhido, o formato e o esqueleto aprovado viram o "material" que
alimenta o Step 0 a seguir.

---

## Step 0: Captura do Material
```

- [ ] **Step 2: Adicionar o branch de lead magnet dentro do Step 3**

Localizar este trecho exato:

```
## Step 3: Definir o Framework de Escrita

**Antes deste step, leia:**
1. `references/voice-personality.md`
2. `references/linkedin-examples.md`
3. `references/vitor-profile-background.md` (scan rápido)
4. `references/icp-ideal-customer-profile.md`

Apresente os quatro frameworks com descrição de *como esse post específico fluiria* em cada um. Para cada framework, escreva 3-5 bullets descrevendo o que cada seção cobriria. É um esqueleto — não um rascunho.

### Os Quatro Frameworks
```

Substituir por:

```
## Step 3: Definir o Framework de Escrita

**Antes deste step, leia:**
1. `references/voice-personality.md`
2. `references/linkedin-examples.md`
3. `references/vitor-profile-background.md` (scan rápido)
4. `references/icp-ideal-customer-profile.md`

**Se o outcome definido no Step 2 é entregar um recurso em troca de comentário (lead
magnet), pule os quatro frameworks abaixo e vá direto pra seção "Framework de Lead
Magnet" no fim deste step.** Pra qualquer outro tipo de post, siga com os quatro
frameworks normalmente.

Apresente os quatro frameworks com descrição de *como esse post específico fluiria* em cada um. Para cada framework, escreva 3-5 bullets descrevendo o que cada seção cobriria. É um esqueleto — não um rascunho.

### Os Quatro Frameworks
```

- [ ] **Step 3: Adicionar a seção "Framework de Lead Magnet" no fim do Step 3**

Localizar este trecho exato:

```
**BAB — Before, After, Bridge**
Melhor para: histórias de transformação. Funciona muito bem para cases de cliente.

**Aguarde a escolha do Vitor antes de seguir.**

---

## Step 4: Definir o Hook
```

Substituir por:

```
**BAB — Before, After, Bridge**
Melhor para: histórias de transformação. Funciona muito bem para cases de cliente.

**Aguarde a escolha do Vitor antes de seguir.**

### Framework de Lead Magnet

Quando o post é lead magnet, não usar os quatro frameworks acima — usar direto esta
estrutura, validada especificamente pra esse tipo de post:

**Hook → Promessa → Solução → CTA**

- **Hook**: mostra que o material é raro e valioso (ver templates 1.1-1.9 no Step 4)
- **Promessa**: o que o leitor recebe, conectada diretamente ao hook — geralmente que a
  entrega é gratuita
- **Solução**: lista escaneável do que tem dentro do material (bullets curtos, um por
  linha)
- **CTA**: pede o comentário, mecânica de entrega decidida no Step 5/Step 6

Escreva o esqueleto (3-5 bullets) de como esse post específico preencheria cada uma
dessas 4 partes, do mesmo jeito que os frameworks acima. Não precisa apresentar como
"opção entre várias" — pra lead magnet essa é a estrutura, sem escolha de framework.

---

## Step 4: Definir o Hook
```

- [ ] **Step 4: Atualizar a abertura do Step 4 pra mencionar os hooks novos**

Localizar este trecho exato:

```
## Step 4: Definir o Hook

**Antes deste step, leia:**
1. `references/hook-templates.md` — leia com atenção. Estude cada categoria e template.
2. `references/icp-ideal-customer-profile.md` (refresh nas dores do público)

**Brevidade é tudo.** Hooks curtos — máximo 1-3 linhas.
```

Substituir por:

```
## Step 4: Definir o Hook

**Antes deste step, leia:**
1. `references/hook-templates.md` — leia com atenção. Estude cada categoria e template.
   A seção "1. Hooks de Lead Magnet" tem 9 templates (1.1 a 1.9) — use a tabela
   "Referência Rápida" no fim do arquivo pra escolher os mais adequados ao ângulo do
   post.
2. `references/icp-ideal-customer-profile.md` (refresh nas dores do público)

**Brevidade é tudo.** Hooks curtos — máximo 1-3 linhas.
```

- [ ] **Step 5: Adicionar o Step 6 depois do Step 5, antes do "Resumo do Processo"**

Localizar este trecho exato:

```
### Após Escrever

Apresente o post no artifact. Pergunte:
- Como ficou? Quer ajustar o tom, comprimento ou ênfase?
- Tem alguma seção para afiar?
- Quer testar um hook diferente?

---

## Resumo do Processo
```

Substituir por:

```
### Após Escrever

Apresente o post no artifact. Pergunte:
- Como ficou? Quer ajustar o tom, comprimento ou ênfase?
- Tem alguma seção para afiar?
- Quer testar um hook diferente?

Se o post é lead magnet, pergunte também: quer registrar esse lead magnet no
Calendário de conteúdo agora (Step 6)?

---

## Step 6: Registrar no Calendário de Conteúdo (opcional, só pra lead magnet)

Só roda se o Vitor confirmar que quer registrar. Post que não é lead magnet não usa
este step.

**1. Consultar o schema do banco.** Rodar `mcp__notion__API-retrieve-a-database` com
`database_id` = `3b4d23fb-42db-801a-bae8-d4317821f230`. Ler as opções reais das
propriedades `Status` e `Canal` (ou nomes equivalentes que aparecerem no schema — os
nomes exatos das propriedades podem ter mudado desde este plano ser escrito). **Nunca
assumir um valor de select sem ter lido o schema real nesta chamada.**

Se a chamada falhar (404, permissão, etc): avisar o Vitor que o Notion não está
acessível nesta sessão (geralmente sinal de conector preso no workspace errado — ver
`references/what-we-do-offer.md` se houver nota sobre isso, ou perguntar ao Vitor
diretamente) e parar o Step 6 aqui. O post já foi entregue no Step 5 — isso não trava
o resultado principal.

**2. Criar a página.** Rodar `mcp__notion__API-post-page` com:
- `parent`: `{"type": "database_id", "database_id": "3b4d23fb-42db-801a-bae8-d4317821f230"}`
- `properties`: título = título do lead magnet; `Canal` = o valor equivalente a
  "LinkedIn" encontrado no schema; `Status` = o valor mais próximo de
  "rascunho"/"planejado" encontrado no schema (nunca o valor equivalente a
  "Publicado" — esta skill não publica nada); `Data de Criação` = data de hoje, se essa
  propriedade existir no schema.

**3. Popular o corpo da página.** Rodar `mcp__notion__API-patch-block-children` no
`block_id` da página recém-criada, adicionando um toggle block por seção, nesta ordem:

- 📝 Descrição/Brief — resumo de 2-3 frases do problema e ICP atacados (do Step -1, se
  rodou; se o Vitor trouxe material pronto sem passar pelo Step -1, resumir a partir do
  Step 1)
- 🎯 Título e criativo — o título do lead magnet
- 📄 Página de Entrega — o esqueleto de `references/lead-magnet-estrutura.md`,
  preenchido pra esse material específico (reaproveitar o que foi produzido no Step -1,
  se rodou)
- ✍️ Copy do post — o texto final do post, exatamente como saiu do Step 5
- 🔗 Link do Tally — `🔲 preencher depois de criar o Tally`
- 🖼️ Mídia do post — `🔲 preencher`
- 💬 DMs de entrega — `🔲 preencher`
- ✅ Checklist de publicação — lista com estes itens, todos desmarcados: "Brief
  estruturado", "Material criado e revisado", "Arquivos no Drive (pasta pública)",
  "Copy aprovada", "Tally criado", "Página de entrega publicada na web", "Redirect do
  Tally configurado e testado ponta a ponta", "Mídia do post finalizada", "Publicado no
  LinkedIn", "Link do post preenchido na propriedade acima"

**4. Confirmar pro Vitor** com o link da página criada.

---

## Resumo do Processo
```

- [ ] **Step 6: Adicionar Step -1 e Step 6 na tabela "Resumo do Processo"**

Localizar este trecho exato:

```
| Step | O que acontece | Vitor escolhe entre |
|---|---|---|
| 0 | Capturar material | — |
| 1 | Analisar conteúdo internamente | — |
| 2 | Sugerir outcomes para o leitor | 10 opções |
| 3 | Sugerir frameworks de escrita | 4 frameworks com esqueletos |
| 4 | Sugerir hooks | 10 opções |
| 5 | Escrever o post | Artifact para iterar |

**Regra de ouro:** Nunca pule um step. O processo existe porque cada decisão constrói a próxima.
```

Substituir por:

```
| Step | O que acontece | Vitor escolhe entre |
|---|---|---|
| -1 | (opcional) Ideação de lead magnet: problema, formato, esqueleto do material | 3-5 problemas, depois formato |
| 0 | Capturar material | — |
| 1 | Analisar conteúdo internamente | — |
| 2 | Sugerir outcomes para o leitor | 10 opções |
| 3 | Sugerir frameworks de escrita (ou framework de lead magnet, se aplicável) | 4 frameworks com esqueletos, ou 1 esqueleto de lead magnet |
| 4 | Sugerir hooks | 10 opções |
| 5 | Escrever o post | Artifact para iterar |
| 6 | (opcional, só lead magnet) Registrar no Calendário de conteúdo | — |

**Regra de ouro:** Nunca pule um step. O processo existe porque cada decisão constrói a próxima.
```

- [ ] **Step 7: Verificar o arquivo inteiro**

Ler `linkedin-writer/SKILL.md` do início ao fim. Confirmar:
- A tabela de referências tem as 2 linhas novas
- Existe "## Step -1: Ideação de Lead Magnet (opcional)" entre a tabela de referências
  e "## Step 0"
- O Step 3 tem o aviso de branch logo após "Antes deste step, leia" e a seção
  "### Framework de Lead Magnet" no fim, antes de "## Step 4"
- O Step 4 menciona os templates 1.1-1.9
- Existe "## Step 6: Registrar no Calendário de Conteúdo" entre o fim do Step 5 e
  "## Resumo do Processo"
- A tabela final tem as linhas -1 e 6
- Nenhum step numerado ficou duplicado ou fora de ordem

- [ ] **Step 8: Commit**

```bash
cd /Users/vitor/.claude/skills
git add linkedin-writer/SKILL.md
git commit -m "linkedin-writer: wire up lead magnet flow (Step -1, Step 3 branch, Step 6)"
```

---

## Verificação final (dry-run manual, sem suíte automatizada)

Depois das 4 tasks completas, rodar um dry-run com exemplo fictício antes de considerar
pronto:

1. Simular Step -1 com ICP "gestor operacional de PME" e dor fictícia "não sabe quanto
   tempo o time realmente gasta com tarefas repetitivas". Confirmar que os problemas
   sugeridos batem com os 4 critérios (pequeno, frequente, doloroso, mal servido) e que
   o formato sugerido faz sentido pro problema.
2. Seguir até o Step 3 e confirmar que o framework usado é Hook → Promessa → Solução →
   CTA, não um dos 4 genéricos.
3. Seguir até o Step 4 e confirmar que pelo menos 1 hook das opções 1.7-1.9 aparece
   entre as 10 sugeridas (não obrigatório usar, só confirmar que a skill sabe que elas
   existem).
4. Step 6 só pode ser testado ao vivo numa sessão com o Notion no workspace certo —
   registrar esse teste como pendência pro Vitor, não bloquear a conclusão do plano por
   causa disso (mesma ressalva já registrada no spec).
