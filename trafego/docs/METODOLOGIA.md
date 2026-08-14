# Metodologia — como a gente analisa e decide

Isto é o "como pensar", não só "como rodar o script". Ler antes de dar um diagnóstico pra qualquer cliente.

## 1. Diagnóstico de gargalo (Grimório)

Antes de mexer em qualquer coisa, identifique em qual das 5 etapas do funil está o problema:

1. **Custo por sessão** (CTR baixo / CPM alto no gerenciador, ou site lento)
2. **Taxa de conversão do site** (anatomia da página, falta de VSL, remarketing, checkout)
3. **Taxa de pagamentos** (boleto vs PIX, cartão recusado, reembolso)
4. **Conversão página → checkout** (botão de compra, convencimento)
5. **Conversão do checkout** (explicação do produto, preço, VSL)

Matriz completa de causa→solução por etapa: `grimorio/grimorio-perpetuos.md` (e o `.pdf` na mesma pasta). Sempre olhar o funil completo (impressions → clicks → LPV → initiate_checkout → purchase) por campanha antes de concluir qual etapa está com problema — nunca conclua só pelo CPA médio da conta (ver seção 3 abaixo, é fácil se enganar).

## 2. CPA real vs CPA-pixel — sempre cruzar com a venda de verdade

O CPA que o gerenciador do Meta mostra é baseado no que o **pixel atribui**, que pode estar errado em qualquer direção: atraso de atribuição, evento duplicado, ou (mais comum) **subcontagem** — o pixel só dispara em compra nova no site, então qualquer venda por outro caminho (renovação de assinatura, boleto que compensa depois, tracking perdido) não aparece ali.

**Sempre que possível, calcule o CPA/ROAS real cruzando gasto do Meta (por campanha) com venda confirmada na plataforma de pagamento** (`node src/vendas.js --cliente "Nome" --since ... --until ...`, filtrando `vendas_novas`, nunca o total bruto — ver `docs/GOTCHAS-TECNICOS.md`). A diferença entre CPA-pixel e CPA-real já revelou, em mais de um cliente, que o produto vendia bem e o número "caro" era distorção de atribuição ou de uma campanha específica puxando a média pra baixo (ver seção 3).

## 3. Não confie no CPA médio da conta — quebre por campanha e por objetivo

Uma conta inteira pode ter CPA médio ruim mesmo com produtos individuais vendendo bem, se uma campanha de gasto alto está puxando a média:
- Uma campanha de **captação de leads** (objetivo `OUTCOME_LEADS`) misturada na mesma conta de campanhas de **venda direta** vai aparecer com "zero conversão" no relatório de vendas — não é falha dela, é métrica errada sendo aplicada. Confira sempre o objetivo/optimization_goal antes de julgar (ver `docs/GOTCHAS-TECNICOS.md`).
- Isole cada família de produto/campanha e calcule o CPA real dela separadamente antes de dar o diagnóstico da conta como um todo.

## 4. "Cliente oculto" — testar a página e o checkout como um lead testaria

Métricas de gerenciador não substituem abrir a página de verdade. Sinal de alerta clássico: **checkout com conversão baixa, mas etapas anteriores do funil saudáveis** (CTR bom, LPV bom, até `initiate_checkout` razoável) — pode ser **clique por curiosidade**: um botão cedo na página, sem preço, que o lead clica só de instinto pra descobrir o valor, chega no checkout sem ter lido o argumento de venda, vê o preço e sai.

**Como testar (navegando a página real, não só lendo código):**
1. Ler a página inteira como um lead leria, do topo ao fim.
2. Mapear todos os CTAs: eles levam direto pro checkout externo, ou são âncoras internas pra uma seção de oferta? Medir a distância (em px) entre o primeiro CTA e onde o preço aparece — mesmo uma âncora interna pode pular a maior parte do conteúdo de confiança.
3. Confirmar se o preço aparece antes de qualquer ação de compra, tanto na LP quanto no checkout externo.
4. Inspecionar o DOM por qualquer mecanismo de captura de lead (form, input, popup) antes do redirecionamento pro checkout — a ausência total disso é um gap comum e concreto.
5. Checar se o checkout externo vem pré-populado com dados do lead ou é 100% manual — formulário longo pesa mais em quem chegou "só de curioso".

**Soluções candidatas quando esse padrão aparece** (não é prescrição fixa, avaliar caso a caso):
- Popup de captação (nome/e-mail/WhatsApp, poucos campos) antes do redirecionamento — resolve falta de remarketing e prepara pré-preenchimento.
- Pré-popular o checkout via parâmetro de URL usando os dados capturados.
- Automação de recuperação de checkout abandonado no evento `initiate_checkout`.
- Testar variante do primeiro CTA levando pra um bloco intermediário em vez de pular direto pro preço.

## 5. Não aceite "inativo"/"requer atenção" como diagnóstico — teste o clique de verdade

Um status de conversão "Inativo" ou "Sem conversões recentes" no gerenciador **não prova nada sozinho** — pode ser: ninguém clicou ainda no botão certo (fácil testar o elemento errado, ex. um widget flutuante em vez do CTA real do header), ou pode ser um bug real (ex. `gtag.js` carregando com um ID de GA4 morto e quebrando a lib inteira).

**Validação real:** pegar o AW-ID/rótulo exato na config da ação de conversão → abrir o site **publicado** (não o repo local) → limpar a rede (`read_network_requests` com `clear:true`) → clicar no elemento certo (por `find`/`ref`, não coordenada) → checar se a request de conversão realmente sai. Se não sair, isolar testando cada `gtag.js` isoladamente (um ID inválido só quebra ele mesmo).

## 6. Escopo do que entregar

Quando um relatório/dashboard é pedido pra uma campanha ou produto específico, o entregável final contém **só** essa campanha/produto — mesmo que outras campanhas da mesma conta sejam relevantes pro contexto geral. Achados fora do escopo pedido valem ser mencionados à parte na conversa, não embutidos no documento final.

## 7. Execução, não instrução

Quando uma alteração numa plataforma de anúncio (Google Ads, Meta) fica difícil de automatizar, o padrão aqui é **insistir e executar**, não devolver um passo a passo pra fazer manualmente. Antes de desistir de uma automação, tentar outra abordagem técnica (ver `docs/GOTCHAS-TECNICOS.md`). Só escalar pra "faça você mesmo" quando há risco real de dano irreversível (ex.: autenticação/2FA que só o dono da conta pode completar) — e nesse caso, explicar o risco, não a dificuldade técnica.

## 8. Ciclo semanal de teste de criativos (infoprodutos perpétuos)

Fluxo padrão: toda semana sobe uma **leva nova de criativos** em campanha de teste; vencedores sobem pra campanha de **Campeões**.

- **Estrutura:** CBO (orçamento no nível da campanha), `bid_strategy: LOWEST_COST_WITHOUT_CAP`, orçamento médio de **R$90/dia por criativo**. Cada conjunto tem `daily_min_spend_target` (piso mínimo garantido, ex. R$45/dia), sem `daily_spend_cap` — garante dado em todos os criativos, mas deixa a Meta alocar mais nos que performam.
- **CPA alvo:** ~33-42% do ticket do produto (ex.: produto de R$597 → faixa aceitável R$200-250, ajustar proporcionalmente pro ticket real).
- **Decisão após atingir o piso de gasto (~5 dias, R$225/criativo):** CPA bem abaixo da faixa → escalar/Campeões. Dentro da faixa → manter testando. Acima da faixa ou zero venda com gasto já no piso → cortar (sinal de gargalo na etapa 1 do Grimório).
- **Upload de vídeo:** sempre protocolo resumível (ver `docs/GOTCHAS-TECNICOS.md`). Thumbnail com `is_preferred: true` é obrigatória pro criativo de vídeo.
- **Agendamento:** criar a campanha `ACTIVE` mas com `start_time` futuro nos conjuntos, pra deixar tudo pronto sem gastar antes da hora (confirme o timezone da conta antes de calcular o horário em UTC).

Passo a passo técnico completo (payloads, targeting, armadilhas de API) fica documentado como skill separada — se ela não estiver disponível no seu ambiente, peça pro André reexportar `~/.claude/skills/ciclo-testes-criativos-meta-ads`.
