# Lead Magnet no linkedin-writer — Design

Data: 2026-08-14
Status: Aprovado, aguardando implementação

## Contexto

O curso "Lead Magnets" (Playbook Lab, transcrito em `playbook-lab-base.md`) descreve um
método de 4 fases pra publicar posts de LinkedIn que oferecem um recurso valioso em
troca de comentário: achar um bom problema, estruturar o material, escrever a copy que
viraliza, e entregar o material. A skill `linkedin-writer` já existe e já cobre bem a
parte de escrever qualquer post (incluindo lead magnet), mas assume que o usuário
**já chega com a ideia e o material prontos** — não cobre achar a ideia, escolher o
formato do material, nem estruturar o material em si.

Além disso, Vitor mantém um banco Notion "Calendário de conteúdo" onde cada post
publicado (ou planejado) vira uma página com propriedades (Autor, Data de Criação,
Link, Status, Canal) e seções em toggle documentando o processo de criação. Hoje isso é
preenchido manualmente depois do post pronto.

## Objetivo

Estender `linkedin-writer` (não criar skill nova) pra cobrir o ciclo completo de lead
magnet: da ideação até o registro no Calendário de conteúdo, mantendo o fluxo de
escrita existente (Steps 0-5) intacto para quem já chega com material pronto.

## Fora do escopo

- Criar o Tally form em si (fica manual, como já é hoje).
- Automação de entrega de DM em massa (a entrega hoje já passa por Tally + sistema
  próprio do Vitor — [[project_captura_leads_linkedin]] — não é responsabilidade desta
  skill).
- Gerar o conteúdo final e completo do material (guia/checklist/planilha) — a skill
  entrega o esqueleto/estrutura, não o documento pronto pra publicar.
- Gatilhos Mentais e monitoria de call — sub-projetos futuros, fora deste spec.

## Arquitetura

`linkedin-writer` ganha um novo ponto de entrada opcional antes do Step 0 existente, e
um novo step opcional depois do Step 5 existente. O meio (Steps 0-5) muda pouco:
Step 3 e Step 4 passam a ter um branch condicional quando o post é um lead magnet.

```
[Step -1: Ideação]  (novo, opcional)
        │  gera o "material" (problema + formato + esqueleto do recurso)
        ▼
[Step 0: Captura do Material]  (existente, sem mudança)
        ▼
[Step 1: Análise do Conteúdo]  (existente, sem mudança)
        ▼
[Step 2: Outcome Principal]  (existente, sem mudança)
        ▼
[Step 3: Framework de Escrita]  (existente + branch lead magnet)
        ▼
[Step 4: Hook]  (existente + hooks de lead magnet somados ao banco)
        ▼
[Step 5: Escrever o Post]  (existente, sem mudança)
        ▼
[Step 6: Registrar no Calendário de Conteúdo]  (novo, opcional)
```

### Step -1: Ideação (novo)

Trigger: usuário pede ideia de lead magnet sem ter material ainda (ex: "preciso de uma
ideia de lead magnet", "não sei que lead magnet criar").

1. Perguntar/confirmar ICP e a dor específica a atacar (reusa
   `references/icp-ideal-customer-profile.md`, já existente).
2. Ler `references/lead-magnet-formatos.md` (novo) e `references/icp-ideal-customer-profile.md`.
3. Sugerir 3-5 problemas candidatos, cada um avaliado pelos critérios do curso: pequeno
   e específico, frequente, doloroso, mal servido no mercado.
4. Para o(s) problema(s) mais fortes, sugerir o formato de material mais adequado
   (dos ~14 tipos em `lead-magnet-formatos.md`).
5. Aguardar escolha do Vitor.
6. Ler `references/lead-magnet-estrutura.md` (novo) e propor o esqueleto do material
   (título, o que cada bloco cobre) — não o conteúdo final, só a estrutura.
7. O problema escolhido + formato + esqueleto viram o "material" que alimenta o Step 0.

### Step 0-2: sem mudança

Fluxo existente funciona igual, recebendo o material da Step -1 (ou material que o
usuário já trouxe pronto, pulando a Step -1 inteiramente — comportamento atual
preservado).

### Step 3: Framework de Escrita (branch lead magnet)

Quando o Step 2 identificar que o post é um lead magnet (outcome = entregar recurso em
troca de comentário), **não** oferecer os 4 frameworks genéricos (PAS/AIDA/CPF/BAB).
Em vez disso, usar diretamente a estrutura validada pelo curso:

**Hook → Promessa → Solução (lista) → CTA**

- Hook: mostra que é algo raro e valioso (ver Step 4)
- Promessa: o que o leitor recebe, conectada ao hook
- Solução: lista escaneável do que tem dentro do material
- CTA: pedir o comentário (mecânica de entrega decidida no Step 6)

Para posts que não são lead magnet, Step 3 continua exatamente como hoje (4 frameworks).

### Step 4: Hook (extensão)

`references/hook-templates.md` ganha 3 templates novos, vindos do curso, marcados como
específicos de lead magnet:
1. "Passei [X horas/dias] analisando como [pessoa/empresa] alcançou [resultado]"
2. "Ajudei [grupo específico] a alcançar [resultado] usando [estratégia/ferramenta]"
3. "Durante [X tempo] trabalhei com [audiência], para alcançar [resultado]"

Continuam valendo as mesmas regras já existentes (curto, sem placeholder aberto, sem
número inventado).

### Step 5: sem mudança

### Step 6: Registrar no Calendário de Conteúdo (novo, opcional)

Depois do post aprovado no Step 5, oferecer registrar no Notion. Se o Vitor topar:

1. Consultar o schema do banco `3b4d23fb-42db-801a-bae8-d4317821f230` via Notion MCP
   (`API-retrieve-a-database`) pra pegar as opções reais de `Status` e `Canal` —
   **nunca assumir valores fixos**, porque não foi possível confirmar o schema durante
   este design (sessão presa em workspace errado do Notion).
2. Criar uma página nova nesse banco com:
   - Título = título do lead magnet
   - Canal = LinkedIn (ou o valor equivalente real do schema)
   - Status = o valor do schema mais próximo de "rascunho/planejado" (nunca "Publicado"
     — a skill não publica nada)
   - Data de Criação = hoje
3. Popular o corpo da página com as seções em toggle, no template com Tally (visto nas
   imagens de referência da conversa):
   - 📝 Descrição/Brief — resumo do problema + ICP (da Step -1, se rodou)
   - 🎯 Título e criativo — título do lead magnet
   - 📄 Página de Entrega — esqueleto do material (da `lead-magnet-estrutura.md`)
   - ✍️ Copy do post — o texto final do Step 5
   - 🔗 Link do Tally — placeholder `🔲 preencher depois de criar o Tally`
   - 🖼️ Mídia do post — placeholder
   - 💬 DMs de entrega — placeholder
   - ✅ Checklist de publicação — os itens do template com Tally, todos desmarcados
4. Se a skill não conseguir acessar o banco (erro 404/permissão — sinal de workspace
   errado, como aconteceu durante este design), avisar claramente e não travar: o post
   já está pronto no Step 5, o registro no Notion é só um passo a mais.

## Erros e casos de borda

- **Vitor já traz material pronto**: Step -1 nunca dispara, fluxo idêntico ao atual.
- **Post não é lead magnet**: Step 3/4 seguem exatamente como hoje, Step 6 não é
  oferecido.
- **Notion inacessível**: Step 6 falha de forma clara e isolada, sem bloquear a entrega
  do post em si (que já aconteceu no Step 5).
- **Schema do Notion mudou / propriedade não existe mais**: mesma regra de todas as
  outras skills deste projeto — nunca inventar valor plausível, perguntar ou marcar
  como pendente.

## Testes

Sem suíte automatizada (skill de conteúdo). Validação:
1. Rodar o Step -1 com um ICP/dor fictício, conferir que os problemas sugeridos batem
   com os critérios (pequeno, frequente, doloroso, mal servido).
2. Rodar o fluxo completo (Step -1 → Step 5) e conferir que o post gerado segue
   Hook → Promessa → Solução → CTA, não um dos 4 frameworks genéricos.
3. Step 6: testar com o schema real do Notion assim que uma sessão tiver a conexão
   correta (workspace Taos Mídia) — este design não pôde validar isso ao vivo.
