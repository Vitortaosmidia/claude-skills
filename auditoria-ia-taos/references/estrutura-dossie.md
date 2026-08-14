# Estrutura do Dossiê Final

`output/dossie-auditoria.md`. 6 seções, seguindo o padrão que já funcionou nas
auditorias entregues. Tamanho de referência: entre 3.000 e 8.000 palavras — o
suficiente pra ser sério sem estourar as 8h de orçamento do serviço em revisão.

Tudo que não tiver base nas fases 1 e 2 vira `🔲 confirmar com cliente`, nunca dado
inventado.

---

## 1. Resumo executivo

Resumo de todo o resto do documento em poucos parágrafos: contexto, principais achados,
top 2-3 oportunidades, e o que se espera de ganho se o cliente seguir o plano. Escrever
por último, depois das outras seções prontas.

## 2. Contexto atual

Avaliação de como a área opera hoje, baseada no discovery: composição do time, nível de
adoção tecnológica, etapas macro do processo, stack usado.

## 3. Diagnóstico aprofundado

- Todos os processos mapeados na Fase 2, com o que cada um custa hoje (tempo, volume,
  frequência de erro) — quantificar desperdício/ineficiência sempre que houver dado
  pra isso.
- Contexto competitivo: comparar o nível de maturidade dessa área com o que costuma se
  ver no mercado (se não houver benchmark real disponível, marcar isso como observação
  qualitativa, não inventar número de mercado).

## 4. Backlog de oportunidades

Lista completa de todas as oportunidades identificadas (um item por processo mapeado,
mais quaisquer oportunidades adicionais que surgiram nas conversas), com a matriz de
impacto × esforço aplicada (ver `matriz-priorizacao.md`) e a projeção de ganho estimada
de cada uma. Ordenar por quadrante: quick wins primeiro.

## 5. Drill-down das iniciativas prioritárias

Pegar as 2-4 iniciativas de maior prioridade (normalmente os quick wins, mais alguma
grande aposta se fizer sentido) e detalhar cada uma:

- **Problema**: por que isso é grave, com os números levantados
- **Solução proposta**: como a automação/IA resolveria isso, em termos práticos
- **Plano de implementação**: passos de alto nível pra construir
- **Métricas de sucesso**: como saber se funcionou

## 6. Roadmap

Sequenciamento das iniciativas (priorizadas + as demais do backlog que fizerem sentido)
ao longo do tempo — fases, não necessariamente 12 meses fixos; ajustar pro tamanho real
do backlog levantado.
