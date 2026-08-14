# Matriz de Priorização (Impacto × Esforço)

Usada na Fase 3 pra ordenar o backlog de oportunidades identificadas no mapeamento de
processos. Aplicar pra cada processo mapeado (arquivo `*-processo-*.md`).

## Impacto (1 a 5)

Baseado no que foi coletado no discovery (Seção 2 e 6) e no mapeamento (tempo, volume,
frequência, dor):

| Nota | Critério |
|------|----------|
| 5 | Processo de alto volume/frequência, ligado direto a uma métrica que a liderança citou como gargalo prioritário, ou dor mencionada com muita ênfase |
| 3-4 | Volume/frequência relevante, mas não é o gargalo nº1, ou ligado a métrica secundária |
| 1-2 | Baixo volume, dor mencionada de passagem, sem ligação clara com meta/objetivo citado |

## Esforço (1 a 5)

Baseado no que foi marcado em "Bloqueadores" e "Ferramentas envolvidas" do processo:

| Nota | Critério |
|------|----------|
| 1-2 | Ferramenta já tem API/integração conhecida, dado limpo, processo simples e linear |
| 3 | Precisa de integração custom mas viável, ou processo com algumas exceções/ramificações |
| 4-5 | Dado sujo ou disperso, ferramenta sem API, processo com muita variação/julgamento humano difícil de automatizar por completo |

Se não tiver informação suficiente pra avaliar impacto ou esforço com confiança,
marcar `🔲 confirmar com cliente` em vez de chutar uma nota.

## Quadrantes

```
Impacto
 alto  │  QUICK WIN        │  GRANDE APOSTA
       │  (fazer primeiro) │  (planejar bem)
       ├────────────────────┼──────────────────
 baixo │  PREENCHIMENTO     │  EVITAR
       │  (se sobrar tempo) │  (não vale o esforço)
       └────────────────────┴──────────────────
         esforço baixo        esforço alto
```

- **Quick win** (impacto ≥4, esforço ≤2): entram no drill-down completo do dossiê, viram
  prioridade 1/2.
- **Grande aposta** (impacto ≥4, esforço ≥3): entram no drill-down se o cliente tiver
  apetite e orçamento pra projeto maior — mencionar no roadmap, não necessariamente na
  prioridade 1.
- **Preenchimento** e **evitar**: aparecem no backlog completo (seção 4 do dossiê), mas
  sem drill-down.

## Projeção de ROI (estimativa, não cálculo financeiro formal)

Pra cada processo priorizado, estimar com o que foi coletado:

```
horas/mês gastas hoje = tempo médio de execução × frequência × nº de pessoas que executam
ganho estimado = horas/mês × % de automação esperado (baixo ~30%, médio ~60%, alto ~85%)
```

Deixar explícito que é estimativa, baseada no que foi relatado nas calls — nunca
apresentar como número garantido. Se o cliente informou custo/hora do time ou ticket
médio, converter horas economizadas em R$ como referência adicional.
