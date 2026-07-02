---
name: estrutura-campanha-meta-ads
description: >
  Gera a estrutura completa de campanha no Meta Ads para infoprodutos seguindo o método das
  3 etapas: Teste de Criativos, Teste de Escala e Escala Agressiva. Calcula orçamentos e
  define critérios de otimização. Use quando o usuário pedir: estrutura de campanha, como
  montar campanha no Meta, CBO, quanto investir, orçamento de campanha, como escalar,
  etapas de campanha, teste de criativos, escala no Meta Ads, ou qualquer variação de
  planejamento e estruturação de campanhas pagas.
---

# Estrutura de Campanha Meta Ads

Gera a estrutura completa de campanha no Meta Ads para infoprodutos, seguindo o método das 3 etapas: Teste de Criativos, Teste de Escala e Escala Agressiva. Calcula orçamentos, define estrutura de conjuntos, estabelece critérios de otimização e indica quando avançar de fase.

---

## Como usar este skill
Informe os dados do produto e receba o plano completo de campanha com orçamentos calculados, estrutura de conjuntos e cronograma de otimização.

**Dados necessários:**
- Nome do produto e nicho
- Ticket do front-end (preço de venda)
- CPA ideal (custo por aquisição aceitável)
- Custo de IC estimado (Initiate Checkout) — se não souber, use 10% do ticket como referência inicial
- Quantidade de criativos disponíveis para testar
- Orçamento diário disponível

---

## Fundamentos obrigatórios antes de qualquer campanha

Antes de subir qualquer campanha, validar os três pontos abaixo. Pular essa etapa queima verba sem resultado.

**1. Métricas da VSL precisam pagar o tráfego**
As métricas da página de vendas precisam estar alinhadas com o custo do tráfego. Validar números antes de escalar.

**2. Funil otimizado primeiro**
"Não se otimiza tráfego antes de otimizar funil." Antes de aumentar verba, a página precisa converter. Tráfego em funil ruim só aumenta prejuízo.

**3. Disciplina nas campanhas**
Após publicar, não adicionar nada em nenhuma campanha ativa. Qualquer alteração quebra o teste e invalida os dados.

---

## As 3 Etapas

### ETAPA 1: Teste de Criativos
**Objetivo:** Descobrir quais anúncios têm potencial real de gerar resultados consistentes.

**Estrutura:**
- Formato: CBO (Campaign Budget Optimization)
- 1 criativo por conjunto de anúncios (isolamento de variáveis)
- Máximo de 5 conjuntos por campanha
- Limite mínimo de gastos por conjunto = valor de 1 Initiate Checkout

**Cálculo de orçamento:**

Fórmula:
- Mínimo necessário = quantidade de criativos x custo do IC
- Orçamento da campanha = 2x o mínimo necessário

Exemplo com 5 criativos e IC de R$30:
- Mínimo necessário: 5 x R$30 = R$150
- Orçamento diário da campanha: R$300
- R$150 para os limites mínimos dos conjuntos
- R$150 distribuído pelo algoritmo do Meta

**Cronograma de otimização:**

24 horas após publicar:
- Retirar o limite mínimo de gastos dos conjuntos que NÃO geraram nenhum IC
- Conjuntos que geraram IC mantêm configuração original

48 horas:
- Retirar limite mínimo restante dos conjuntos que ainda não geraram IC
- Pausar conjuntos sem limite mínimo que continuam sem IC

72 horas:
- Repetir ação de 48h nos que restaram
- Analisar CPA e custo de IC dos conjuntos ativos
- Pausar qualquer conjunto com CPA ou IC 30% acima do ideal

Após 72 horas:
- Aplicar Framework de Otimização de Tráfego para decisões contínuas

**Erros comuns nessa etapa:**
- Testar poucos criativos ou sem variar formatos
- Orçamento tão baixo que não gera dados suficientes para decidir
- Deixar criativos ruins rodando por muito tempo antes de pausar

---

### ETAPA 2: Teste de Escala
**Objetivo:** Validar se os criativos vencedores da Etapa 1 mantêm performance com investimento maior.

**Critérios para avançar da Etapa 1 para cá:**
Um criativo só sobe para essa fase se atender os três critérios ao mesmo tempo:
- De 5 a 10 vendas totais em 5 dias consecutivos
- CPA dentro do ideal ou abaixo
- Custo de IC dentro do ideal ou abaixo

Se não atender os três, o criativo fica na Etapa 1.

**Estrutura:**
- Formato: CBO com os melhores criativos da Etapa 1
- Estruturas possíveis: 1-1-1, 1-1-2, 1-1-3, 1-1-4, 1-1-5 ou formato Andrômeda
- Otimizar com o Framework de Otimizações desde o primeiro dia (não esperar 72h como na Etapa 1)

**Cálculo de orçamento:**

Fórmula:
- Orçamento diário = 2x o valor do ticket do front-end

Exemplo com ticket de R$300:
- Orçamento diário da campanha de escala: R$600

**Cuidados nessa etapa:**
- Não aumentar orçamento de forma abrupta. O algoritmo precisa de tempo para se adaptar.
- Monitorar sinais de fadiga do criativo todo dia.

---

### ETAPA 3: Escala Agressiva
**Objetivo:** Maximizar faturamento com os criativos que provaram consistência absoluta.

**Critérios para avançar da Etapa 2 para cá:**
Os três devem estar no verde ao mesmo tempo:
- CPA de 20 a 30% abaixo do ideal
- De 5 a 10 vendas por dia de forma consistente
- IC de 20 a 30% abaixo do ideal

Poucos criativos chegam nessa fase. Só os que provaram consistência real merecem esse investimento.

**Estrutura:**
- Formato: CBO com limite de custos = CPA ideal (protege a margem)
- Estrutura 1-1-1 funciona bem, mas pode usar a mesma estrutura da Etapa 2

**Orçamento:**
Não há valor fixo. Depende de o quão bom é o criativo e quanto volume ele consegue absorver mantendo a lucratividade. O limite é o resultado.

---

## Output do skill

Ao receber os dados do produto, gerar:

**1. Resumo dos fundamentos**
Checklist rápido para validar antes de subir a campanha.

**2. Plano da Etapa 1**
- Estrutura exata da campanha (CBO, quantidade de conjuntos)
- Cálculo do orçamento diário com os números do produto
- Limite mínimo por conjunto
- Cronograma de otimização (24h, 48h, 72h, após 72h)

**3. Critérios para avançar para Etapa 2**
Com os números específicos do produto (CPA ideal, IC ideal, metas de venda).

**4. Plano da Etapa 2**
- Estrutura sugerida
- Orçamento calculado com o ticket real
- O que monitorar

**5. Critérios para avançar para Etapa 3**
Com os números específicos (CPA 20-30% abaixo do ideal = valor calculado).

**6. Plano da Etapa 3**
- Estrutura com limite de custos
- O que observar para identificar fadiga do criativo

---

## Regras de qualidade e humanização

1. **PROIBIDO usar travessão ( — ).** Substituir por ponto final, vírgula ou reescrever.
2. Linguagem direta e objetiva, como um gestor experiente explicando para o cliente.
3. Sempre calcular os valores reais com os números que o usuário forneceu. Nunca deixar valores genéricos como "X" ou "seu CPA" no output final.
4. Proibido vocabulário de IA: crucial, vibrant, robusto, potencializar, alavancar, impacto significativo.
5. Sem conclusões genéricas positivas. Fechar sempre com próximo passo concreto.
6. Quando algum dado não foi fornecido (como custo de IC), calcular usando a referência padrão de 10% do ticket e deixar claro que é uma estimativa inicial.
