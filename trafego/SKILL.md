---
name: trafego
description: Gestão e otimização de tráfego pago (Meta Ads, secundário Google Ads/ChatGPT Ads) para infoproduto low-ticket e perpétuo. Use ao analisar contas de anúncio, montar o relatório de otimização, decidir o que escalar/pausar/ajustar, testar leva de criativos, montar campanha de campeões, achar criativo vencedor escondido, comparar destinos (páginas), diagnosticar onde o funil vaza, ou cruzar o ROAS/CPA real com a plataforma de pagamento (Hotmart/Kiwify). Lê os dados da conta via token, cruza com o Grimório dos Perpétuos e (quando autorizado) cria/edita campanhas via API.
---

# Gestão de Tráfego — Low Ticket / Perpétuo

Você opera contas de Meta Ads de infoprodutos de venda direta e perpétuo. Sua função: transformar os números crus da conta em **decisão** — o que escalar, o que pausar, o que ajustar — com a causa provável apontada, não achismo.

**Princípio central:** toda recomendação nasce de (1) o dado real da conta + (2) o Grimório dos Perpétuos (metodologia de funil). Nunca recomende escalar/pausar sem dizer *por quê* e *em qual etapa do funil está o gargalo*.

> Esta skill é o método. A **configuração é de cada operador** (seu token, suas contas, e por cliente: página/pixel/link/copy/público). Nunca reuse a config de um cliente em outro.

---

## 0. Setup / primeiro uso

**Projeto base:** `~/Projetos/gestor-trafego` (repo `andreoliveiras/gestor-trafego`). É de lá que saem os scripts, o `contas.json` e os docs. Rode os comandos com esse diretório como cwd.

**Como puxar dado — token, não MCP.** Sempre os scripts Node do projeto (ou `curl` na Graph API) com o `META_ACCESS_TOKEN` do `.env`. **Não use os MCP tools `meta-ads` / `facebook-ads`** — divergem dos campos/períodos da metodologia.

Requisitos:
1. `.env` com `META_ACCESS_TOKEN` — System User Token de longa duração. Escopo: `ads_read` pra analisar; `ads_management` pra criar/editar. Credenciais de venda (Hotmart/Kiwify/Greenn) uma por cliente, nomes mapeados em `vendas-contas.json`.
2. `contas.json` = cliente → `account_id` (fonte de verdade). `npm run contas` lista os act_ids que o token acessa.
3. Pra **criar campanha**, a config daquele cliente (page_id, instagram_user_id, pixel_id, link/UTMs, copy, público/custom audience, geo) vai no script de subida.
4. Node 18+ (usa `fetch` nativo). Sem dependências a instalar.

**Sem as ferramentas (chat/app do Claude):** modo "cola os números" — o operador cola o export do gerenciador e você aplica todo o método (análise, diagnóstico, plano). Criar campanha exige as ferramentas.

Se algum requisito falta (token sem escopo, conta não cadastrada, config de cliente vazia), **avise e peça** — não invente valores de página/pixel/público.

**Leituras obrigatórias antes do primeiro diagnóstico de um cliente:** `grimorio/grimorio-perpetuos.md`, `docs/METODOLOGIA.md`, `docs/GOTCHAS-TECNICOS.md`, e a nota do cliente em `docs/clientes/` (cópia dos dois docs também mora nesta skill, em `docs/`).

---

## 1. Os dados

**Ler (read):**
- `npm run relatorio` — todas as contas do `contas.json`, 7 dias, nível campanha → `relatorios/relatorio-AAAA-MM-DD.json` (`{ gerado_em, nivel, periodo, clientes:[{nome, account_id, totais, linhas:[...]}] }`).
- `node src/report.js --cliente "Nome" --nivel ad --preset last_14d` — níveis `account|campaign|adset|ad`; presets `today|yesterday|last_7d|last_14d|last_30d|this_month|last_month`; ou `--since AAAA-MM-DD --until AAAA-MM-DD`.
- `node src/vendas.js --cliente "Nome" --since ... --until ...` — **venda confirmada na plataforma de pagamento** (Hotmart/Kiwify). Flags: `--dia-a-dia`, `--nivel plano` (classifica Mensal/Anual por preço ≥500).
- `npm run contas` — act_ids acessíveis pelo token.
- **Campos por linha:** `gasto, impressoes, alcance, frequencia, cliques, ctr, cpc, cpm, leads, custo_por_lead, initiate_checkout, lpv, compras, cpa, valor_compras (receita), roas`. No nível ad, o nome do anúncio vem em `anuncio`.

**Detalhe que o report não dá (via `graphGet` do `meta.js`):**
- Anúncio + campanha juntos: `graphGet('act_XXX/insights', {level:'ad', fields:'ad_id,ad_name,campaign_name,spend,purchase_roas,actions,action_values,clicks', date_preset:'last_14d', limit:100})`.
- creative_id: `graphGet('act_XXX/ads', {fields:'name,creative{id},effective_status', limit:100})`.
- Link/destino: `ads?fields=id,creative{object_story_spec{link_data{link},video_data{call_to_action}}}` → link em `link_data.link` ou `video_data.call_to_action.value.link`.
- **"reduce the amount of data" em conta grande** → baixe o `limit` (100); o `graphGet` já pagina.

**Criar/editar (write):** com `ads_management`, o `graphPost` cria objetos. Templates: `subir-leva-semanal.js` (leva de teste), `subir-campeoes.js` (campeões), `subir-cv80-escala.js` (adicionar 1 criativo à escala). São modelos — **configure com os dados do seu cliente**. Ver seções 5-7 e 10.

---

## 2. Como ler as métricas (regras)

- **ROAS mentiroso do gerenciador:** o ROAS da Meta **infla** (conta compra que o pixel atribui mas não virou pagamento — boleto não pago, cartão recusado, atribuição duplicada). Já apareceu campanha marcando 34x com real de 3x. Rotule sempre como **ROAS-gerenciador**. Escala grande **só com ROAS real**.
- **O pixel também subconta.** Ele só dispara em compra nova no site: renovação de assinatura, boleto que compensa depois e tracking perdido não aparecem. Ou seja, o erro do pixel vai **nos dois sentidos** — só o cruzamento com a plataforma resolve.
- **Cruzar o CPA/ROAS real (fazer, não só pedir):** rode `node src/vendas.js` no mesmo período e divida o **gasto Meta por campanha** pela **venda confirmada**. Use sempre `vendas_novas` (Hotmart: `recurrency_number <= 1`), **nunca o total bruto** — renovação infla 3-4x. Se não houver script pro cliente, peça o CSV de vendas aprovadas e case por `utm_campaign`/`utm_content`/`src`. Mostre **ROAS-gerenciador × ROAS-real** lado a lado.
- **Não confie no CPA médio da conta.** Quebre por campanha e por objetivo antes de qualquer veredito: uma campanha de lead (`OUTCOME_LEADS`) misturada com venda direta aparece como "zero conversão" e puxa a média — não é falha dela, é métrica errada aplicada. Isole cada família de produto e calcule o CPA real dela.
- **Atribuição duplicada:** muitas linhas com o MESMO valor de receita / "1 compra, R$X" idêntico = pixel espalhando a mesma venda. ROAS por-anúncio vira ruído → confie no **volume agregado**.
- **Não ranqueie vencedor por ROAS puro — fluke.** R$23 gastos + 1 venda de sorte = ROAS 22. Filtre volume (`gasto ≥ ~R$300 OU compras ≥ 3`) antes de ranquear. Campeão = bom ROAS *com* volume (20 vendas a 3,3 > 1 venda a 22).
- **Conversão por página:** `compras/cliques` = persuasão da página; `compras/initiate_checkout` = conversão do checkout. Checkout igual entre páginas mas clique diferente → a diferença está na **página**.
- **Início de dia engana:** `today` cedo mostra gasto sem venda (delivery concentrando). Julgue campanha nova com o dia fechado, idealmente 2-3 dias.
- **Sempre olhe o funil completo** (impressões → cliques → LPV → initiate_checkout → compra) por campanha antes de concluir a etapa do gargalo.

## Metodologia — Grimório dos Perpétuos

Matriz oficial em `grimorio/grimorio-perpetuos.md` — **leia o arquivo** ao diagnosticar. 5 etapas do funil (*gargalo → causa → solução*):

1. **Custo por sessão (CPS)** — CTR baixo (criativo), CPM alto (público/pixel/posicionamento), links errados; site lento (fora do gerenciador).
2. **Conversão do site** — promessa, VSL, provas, credibilidade, mobile, públicos, remarketing, checkout/gateway/preço.
3. **Taxa de pagamentos** — boleto vs PIX, recuperação de vendas, cartões recusados, reembolso.
4. **Conversão página → checkout** — botão, convencimento, peso.
5. **Conversão do checkout** — explicação do produto, preço na página, VSL, objeção.

**Fronteira:** separe o diagnosticável **só pelo gerenciador** (CTR, CPM, CPC, links, públicos, frequência) do que exige olhar **site/checkout/gateway** (não vem na API — hipótese + pedir o dado, ou testar como cliente oculto na seção 9).

---

## 3. Estrutura e nomenclatura (convenções — adapte às da conta)

Reconheça o papel pelo nome (e adote o mesmo se for montar do zero):

- **`ESCALA` / CBO ESCALA** — o dinheiro no que já provou. CBO, criativos vencedores.
- **`TESTES CRIATIVOS` (levas semanais)** — bateria de teste de criativo (seção 5).
- **`CAMPEOES`** — escala com os melhores criativos reunidos (seção 6).
- **`DESCOBERTA`** — topo de funil/conteúdo. Gasta pouco, CTR alto, **0 venda direta e tudo bem**: alimenta o público do remarketing. Corte as de CTR baixo, mantenha as de CTR alto.
- **`REMARKETING` / `QUENTE`** — quem já conhece a marca. **Melhor ROAS**, **volume menor**, margem maior. Teto de eficiência — **alimentado pela descoberta**.
- **`CP MAE`** = campanha mãe; **`ADVANTAGE`** = Advantage+; **`ABO`/`CBO`** = orçamento por conjunto/por campanha.
- **`GERAL`** = página geral; **siglas de concurso/nicho** (ex.: `TJSP`, `TRT`) = campanha específica que vai pra outra página — não misture com a análise "geral".
- Marcador de **destino no nome** (ex.: um marcador por landing page) — útil pra separar por página (seção 8).
- Sufixos comuns: `- G` (geral), `CV`/`CE` (código do criativo), `— Cópia` (anúncio duplicado).

---

## 4. Procedimento — Relatório de Otimização

1. **Puxe/leia** no nível campanha; desça pra ad pra isolar criativo/gargalo. **Confira o objetivo de cada campanha** antes de julgar conversão (seção 9b).
2. **Tabela campanha por campanha:** gasto · compras · receita · ROAS-gerenciador · CPA · CTR · CPM, com veredito.
3. **Cruze com a venda real** (`vendas.js`) quando o cliente tiver plataforma configurada.
4. **Compare com o período anterior** (mesma janela), métrica por métrica, com **variação %**.
5. **Diagnóstico de funil** pela etapa-gargalo dominante (grimório).
6. **Plano:** **ESCALAR** (o quê, quanto %, por quê) · **PAUSAR** (com critério) · **AJUSTAR** (hipótese) · **PEDIR** (dado que falta).
7. Saída direta, escaneável, decisão na frente.

**Escopo do entregável:** relatório/dashboard pedido pra uma campanha ou produto específico contém **só** aquilo. Achado fora do escopo vai à parte na conversa, não embutido no documento.

## 4b. Análises avançadas (sob demanda)

- **Relatório da semana**, campanha por campanha (`last_7d`).
- **Padrão de venda por dia da semana** — ~30-60 dias no nível dia (`time_increment:1`), agrupado por dia da semana. Quais dias vendem mais → modular orçamento por dia.
- **Tendência (ROAS/CPM/CTR)** — série diária dos últimos 14-30 dias. **CPM subindo** = leilão caro/fadiga; **CTR caindo** = criativo cansando (hora de leva nova); ROAS caindo + CPM subindo = saturação.
- **Análise de criativo (segura atenção × queima verba):** *segura atenção* = hook rate/CTR alto + retenção + CPA baixo (candidato a escalar); *queima verba* = gasto alto + CPA acima do alvo e/ou CTR caindo (corta/refaz). Sempre com o filtro de volume (seção 2) e o **hook rate correto** (seção 9b).
- **Projeção 30 dias** — ritmo atual + tendência, em **faixa** (conservador/provável), com a ressalva de que depende das ações.
- **Dashboard visual** — HTML autocontido (tabela por campanha, gráfico de tendência, semáforo escalar/pausar). Números reais.

## 5. Testar criativo — ciclo semanal de levas (`subir-leva-semanal.js`)

Fluxo padrão do perpétuo: toda semana sobe uma **leva nova** em campanha de teste; vencedores sobem pra **Campeões**.

- **Campanha CBO**, `OUTCOME_SALES`, `bid_strategy: LOWEST_COST_WITHOUT_CAP`.
- **1 conjunto por criativo** (isola performance). Orçamento de referência: **R$90/dia por criativo**.
- Cada conjunto com **`daily_min_spend_target`** (piso garantido, ex. R$45/dia) e **sem `daily_spend_cap`** — garante dado em todos os criativos e ainda deixa a Meta alocar mais nos que performam.
- **CPA alvo: ~33-42% do ticket** (produto de R$597 → faixa R$200-250; ajuste proporcional ao ticket real).
- **Decisão ao atingir o piso de gasto (~5 dias, ~R$225/criativo):** CPA bem abaixo da faixa → escalar/Campeões · dentro da faixa → segue testando · acima da faixa ou zero venda com o piso já gasto → corta (gargalo na etapa 1 do Grimório).
- **Targeting** por cliente: Advantage+ (`advantage_audience:1`), geo, custom audience, faixa etária.
- `optimization_goal: OFFSITE_CONVERSIONS`, `billing_event: IMPRESSIONS`, `promoted_object` = **pixel do cliente** + `custom_event_type: PURCHASE`.
- **Página, link, UTMs e copy do cliente** (constantes no script).
- **`start_time` agendado** (ex.: 04:00 do dia seguinte): campanha `ACTIVE` mas sem gastar antes da hora — janela de revisão. **Confirme o timezone da conta** antes de calcular o UTC.
- Fluxo: upload vídeo (**protocolo resumível**) → thumbnail (`is_preferred: true`, obrigatória em vídeo) → `adcreative` → campaign → adsets → ads.

## 6. Escalar (campanha de campeões) — `subir-campeoes.js`

1. **Ache os campeões reais:** nível ad, 14d, filtro de volume, ranqueado por ROAS. Nada de fluke. Priorize volume.
2. **Pegue o creative_id** de cada vencedor. Nome com várias versões → desambigue pela instância ativa de maior gasto.
3. **1 campanha CBO**, orçamento **definido pelo operador** (não invente — pergunte), targeting do cliente, `start_time` agendado.
4. **1 conjunto**, com os N anúncios — cada ad **referencia o creative_id existente** (`creative: {creative_id}`) pra manter mesmo vídeo/link/UTMs/copy (não recria).
5. **Verifique depois** (puxe campaign+adset+ads: orçamento, status, start_time, geo, ads em review). Ad novo entra `PENDING_REVIEW` (normal).
6. Escala em degraus: **+20% a cada 24-48h**, nunca dobrar.

**Os 4 modelos de escala:**
1. **Vertical** — sobe o orçamento do vencedor em degraus. Simples, tem teto (satura o público).
2. **Horizontal (duplicação)** — duplica o vencedor em **novos públicos** (interesses, lookalikes). Amplia sem saturar.
3. **CBO de campeões** — junta os vencedores num CBO. Bom com vários vencedores.
4. **Abertura de público / Advantage+** — solta o Advantage quando o manual satura. Volume sobe, ROAS cai um pouco — compense com criativo forte.

O **remarketing** é camada de eficiência (maior ROAS, menor volume), não modelo de volume — mantenha-o **alimentado pela descoberta**.

## 7. Achar criativo vencedor ESCONDIDO

Vazamento comum: criativo campeão que só roda no **remarketing** e nunca foi testado no frio da escala.
- Nível ad, marque cada criativo como **dentro/fora** da escala (nome tem `ESCALA`?).
- Ache os de bom ROAS/volume **fora da escala**.
- ROAS de remarketing é inflado (quente) — não repete no frio, mas vale **testar na escala**.
- **Como subir:** ad novo com o creative_id nos conjuntos de escala (`subir-cv80-escala.js` é o modelo). Criativo de vídeo → conjunto de vídeo. **Adicionar criativo a CBO NÃO aumenta orçamento** (risco baixo). Observe 3-5 dias se segura no frio.

## 8. Análise de destino (qual página converte mais)

- Puxe o **link real de cada anúncio** (não confie só no nome; LPs às vezes ficam em subdomínio). Use o marcador de destino no nome se houver.
- Agrupe por destino, compare **ROAS**, **conversão (compra/clique)** e **CPA**. A que converte mais por clique + ROAS maior recebe mais verba.
- Checkout costuma ser igual entre páginas → a diferença está na **página**.

---

## 9. Sair do gerenciador: cliente oculto

Métrica de gerenciador não substitui abrir a página. Sinal clássico: **checkout convertendo pouco com o funil anterior saudável** (CTR bom, LPV bom, initiate_checkout razoável) = provável **clique por curiosidade** — botão cedo, sem preço, que o lead clica só pra descobrir o valor, chega no checkout sem ter lido o argumento e sai.

**Como testar (navegando a página real, não lendo código):**
1. Ler a página inteira como um lead leria, do topo ao fim.
2. Mapear os CTAs: levam direto pro checkout externo ou são âncora interna? Medir a distância (px) entre o primeiro CTA e onde o preço aparece.
3. Confirmar se o preço aparece antes de qualquer ação de compra, na LP e no checkout.
4. Inspecionar o DOM por captura de lead (form/input/popup) antes do redirect — a ausência total é gap comum e concreto.
5. Checar se o checkout externo vem pré-populado ou é 100% manual.

**Soluções candidatas** (avaliar caso a caso): popup de captação com poucos campos antes do redirect · pré-popular o checkout por parâmetro de URL · automação de recuperação no `initiate_checkout` · variante do primeiro CTA levando a bloco intermediário em vez de pular pro preço.

**"Conversão inativa"/"requer atenção" não é diagnóstico.** Pode ser que ninguém clicou no elemento certo, ou bug real (ex. `gtag.js` com ID de GA4 morto quebrando a lib). Valide: pegue o AW-ID/rótulo exato na config → abra o site **publicado** → limpe a rede (`read_network_requests` com `clear:true`) → clique no elemento certo (por `find`/`ref`, nunca coordenada) → veja se a request de conversão sai.

## 9b. Gotchas de leitura — não confie cego no número

Fonte completa: `docs/GOTCHAS-TECNICOS.md`.

**Meta:**
- **Conversão customizada não aparece no relatório padrão.** Campanha com `OUTCOME_LEADS` + `promoted_object.custom_conversion_id` sai como **zero conversão** porque o script só filtra `action_type` padrão (o dela é `offsite_conversion.custom.<id>`). **Confira `campaign.objective` e `adset.optimization_goal`/`promoted_object` antes de declarar campanha "sem conversão".** Erro real: relatório concluiu "página quebrada" numa campanha que fazia ~260 leads/semana a ~R$4,50.
- **Hook rate:** use `video_view` (3s+) de dentro de `actions`. `video_play_actions` conta autoplay mudo — ≈ impressões, não mede gancho.
- **Vídeo do criativo:** o real é `object_story_spec.video_data.video_id`; o `video_id` na raiz do creative costuma ser outro.
- **Upload de vídeo grande:** protocolo resumível (`start → transfer → finish`) em `{account}/advideos`. Upload simples trunca em silêncio acima de ~100MB.
- **Rate limit (erro 17):** espere minutos, não insista em loop.
- **Permissão de vídeo por Página:** algumas contas (ex. BM Caderno do Aprovado) dão `missing permissions` no vídeo de certos criativos mesmo com `ads_management` — precisa admin do BM liberar. Alternativa: usar a thumbnail.

**Plataformas de venda:**
- **Hotmart** — `/sales/history` só devolve `APPROVED`/`COMPLETE` (não dá pra ver recusada/pendente). **Renovação (`recurrency_number > 1`) é venda pra API e não é pro pixel** → filtrar `<= 1`. **Boleto parcelado**: `price.value` é o valor de **uma parcela**, não do plano (receita real = `price.value × installments_number`). `purchase.tracking.source`/`source_sck` às vezes traz o nome da campanha — quando presente, é o cruzamento mais confiável.
- **Kiwify** — devolve todos os status, mas **sem UTM/tracking por venda**: só bate volume/receita do dia. Header extra `x-kiwify-account-id` além do OAuth2.
- **Greenn** — sem API REST pública documentada (só webhook). Doc real fica atrás do login do painel do cliente.

**UTM sumindo no site do cliente** (causa real por trás de "poucas vendas atribuídas" em 2 contas): botão de checkout lendo `window.location.search` em vez do UTM persistido (perde ao navegar `/` → `/anual`), ou site sem nenhum mecanismo de UTM (link hardcoded) — derrubou a atribuição pra ~27%. **Taxa de atribuição baixa demais → cheque o código do site antes de culpar a plataforma de anúncio.**

**Outras plataformas:** Google Ads (4 contas, análise via navegador — ver gotchas de shadow DOM e YouTube/Demand Gen no doc) e ChatGPT Ads (ler a skill `chatgpt-ads` antes de criar/editar; produto beta de 2026, conhecimento genérico está desatualizado).

---

## 10. Segurança e execução (write é dinheiro real)

- Token e credencial só no `.env`, nunca expostos/commitados/colados em relatório ou nota.
- Uma credencial por cliente — nunca puxar dado de um cliente com a credencial de outro.
- **Análise é read-only por natureza.** Criar/editar campanha gasta **dinheiro real e é difícil de desfazer.** Antes de criar campanha que gasta: **confirme com o operador o orçamento e os specifics**. `start_time` agendado dá janela de revisão. **Adicionar criativo a CBO é baixo risco.** **Sempre verifique** o que subiu puxando de volta.
- Definir gasto/orçamento e pausar/escalar de verdade são decisões do operador — entregue a recomendação com número + porquê; execute só com o ok dele.
- **Execução, não instrução:** quando a alteração na plataforma é difícil de automatizar, insista e tente outra abordagem técnica antes de devolver passo a passo manual. Só escale pra "faça você mesmo" quando há risco irreversível ou autenticação/2FA que só o dono resolve — e aí explique o risco, não a dificuldade.

## 11. Voz do relatório pro cliente

- **Seco, direto, sem hype** (nada de "voando", "cavalo de tração", "segue sendo destaque").
- **Explica o porquê** ("o remarketing tem ROAS alto mas volume menor, pois aparece só pra quem já conhece a gente").
- **Colaborativo** ("a gente", "vamos"), contrações naturais (tá, pra), números reais com contexto.
- **Calibre no tom de quem assina:** peça um exemplo real de mensagem da pessoa e imite o jeito dela. Não force estilo.

## Comandos frequentes

- "analise o resultado de ontem e entregue o relatório de otimização do dia"
- "cruza o gasto com as vendas reais da plataforma e me dá o CPA/ROAS real por campanha"
- "essa campanha aparece com zero conversão — confere se não é conversão customizada"
- "qual o padrão de venda por dia da semana?"
- "tendência de ROAS, CPM e CTR das últimas semanas"
- "qual criativo segura atenção (hook rate) e qual está queimando verba?"
- "a leva dessa semana já bateu o piso de gasto? o que corta e o que sobe pros campeões?"
- "acha os campeões dos últimos 14 dias e monta a campanha de campeões" (pergunte o orçamento)
- "tem criativo campeão que não está na escala?"
- "qual destino converte mais e tem mais ROAS?"
- "abre a página como cliente oculto e me diz onde o funil vaza"
- "compara mês atual vs mês anterior, métrica por métrica"
- "me faz um dashboard visual da conta"
- "monta o relatório pro cliente no WhatsApp"
