---
name: auditoria-ia-taos
description: >
  Conduz o processo de Auditoria de IA da Taos AI (diagnóstico estruturado de uma área
  do cliente pra identificar onde aplicar IA/automação, com que impacto e em que ordem
  de prioridade), do discovery com liderança até o dossiê final e a apresentação.
  Use quando o usuário pedir: começar/iniciar uma auditoria de IA, rodar discovery de
  cliente, mapear processo de um cliente, gerar dossiê de auditoria, gerar apresentação
  da auditoria, ou qualquer variação de execução do serviço de Auditoria de IA (produto
  fixo de R$1.500, 30 dias corridos, 8h de trabalho real) pra um cliente.
---

# Auditoria de IA — Taos AI

Serviço fixo da Taos AI: R$1.500, 30 dias corridos pra entregar, ~8h de trabalho real.
Roda em 3 fases espalhadas por várias sessões (calls em dias diferentes), não numa
tacada só. O estado de cada cliente vive numa pasta local, não na conversa — porque a
conversa de hoje não vai estar disponível quando você voltar em 2 semanas pra continuar.

---

## Regras absolutas

1. **Nunca inventar número ou métrica do cliente.** O que não foi dito na call ou
   preenchido no formulário vira `🔲 confirmar com cliente` — nunca um valor plausível
   inventado pra preencher a lacuna.
2. **Dossiê final exige insumo mínimo.** Só gerar o dossiê (fase 3) se a pasta do cliente
   tiver pelo menos 1 discovery preenchido E pelo menos 1 processo mapeado. Se faltar,
   avisar o que falta e não gerar.
3. **Sempre perguntar a área no início de uma auditoria nova.** O formulário de discovery
   e o mapeamento de processo são genéricos, mas as perguntas precisam ser adaptadas pro
   vocabulário da área (vendas, atendimento, operação, financeiro, etc) antes de usar.
4. **Alertar sobre orçamento.** O serviço vende 8h reais de trabalho. Se o cliente já tem
   mais de 5 processos mapeados, avisar que isso provavelmente estoura o orçamento antes
   de continuar mapeando mais um.
5. **O dossiê e a apresentação saem pra revisão, não pra envio direto.** Sempre lembrar
   Vitor de revisar e ajustar antes de mandar pro cliente — isso é reflexo do julgamento
   dele, a IA só monta o esqueleto.

---

## Onde vive o trabalho de cada cliente

Toda auditoria em andamento mora em `~/auditorias-ia/<slug-do-cliente>/`:

```
~/auditorias-ia/<cliente>/
├── contexto-cliente.md              # pesquisa sobre a empresa (fase 0)
├── discovery/
│   ├── formulario-preenchido.md
│   └── transcript-*.md              # transcrições brutas das calls de discovery
├── mapeamento-processos/
│   ├── <cargo>-processo-<N>.md      # um arquivo por processo mapeado
│   └── transcript-*.md              # transcrições brutas das calls de shadowing
└── output/
    ├── dossie-auditoria.md
    ├── matriz-priorizacao.md
    └── apresentacao.pptx
```

Se a pasta do cliente não existir ainda, criar com `slug-do-cliente` em kebab-case a
partir do nome informado.

---

## Fase 0 — Iniciar auditoria nova

Quando o usuário pedir pra começar uma auditoria de cliente novo:

1. Perguntar: nome do cliente e a área que vai ser auditada (vendas, atendimento,
   operação, financeiro, marketing, etc — qualquer área, não só comercial).
2. Criar a estrutura de pastas acima.
3. Perguntar se já tem contexto sobre a empresa (site, segmento, o que faz) — se sim,
   escrever um resumo em `contexto-cliente.md`; se não, oferecer pesquisar (WebSearch/
   WebFetch) e escrever o resumo.

---

## Fase 1 — Discovery (com liderança: donos, diretores, gerentes)

Objetivo: entender o negócio, as metas, os gargalos de visão estratégica, e escolher
quais processos valem a pena mapear na Fase 2. **Não é papo operacional** — quem
participa dessa call não executa o processo no dia a dia, então não adianta perguntar
"como você preenche o CRM depois da venda".

1. Ler `references/formulario-discovery.md` e adaptar as perguntas pro vocabulário da
   área informada na Fase 0 (ex: "canais de aquisição de leads" vira "canais de entrada
   de chamados" pra atendimento, "ciclo médio de venda" vira "tempo médio de resolução"
   etc — adaptar o sentido, não só trocar palavra por palavra).
2. Se o usuário colar uma transcrição de call já gravada: extrair as respostas pra cada
   seção do formulário direto da transcrição. Salvar a transcrição bruta em
   `discovery/transcript-<data>.md` e o formulário preenchido (ou atualizado, se já
   existir um) em `discovery/formulario-preenchido.md`.
3. Se não tiver transcrição ainda (call ao vivo ou planejamento pré-call): apresentar o
   formulário adaptado pra conduzir a call, ou entregar pronto pra colar as respostas.
4. No fim, listar pra Vitor: quais funções/cargos dessa área existem (pra saber quem
   entrevistar na Fase 2) e o que ficou marcado como `🔲 confirmar com cliente`.

---

## Fase 2 — Mapeamento de processos (shadowing com quem executa)

Objetivo: documentar 3 a 5 processos-chave por função, com profundidade suficiente pra
avaliar o quanto são automatizáveis. Uma ou duas sessões por função/cargo.

1. Ler `references/template-mapeamento-processo.md`.
2. Se o usuário colar transcrição de call de shadowing: identificar o(s) processo(s)
   discutidos e preencher um arquivo por processo em
   `mapeamento-processos/<cargo>-processo-<N>.md`, seguindo o template. Salvar a
   transcrição bruta em `mapeamento-processos/transcript-<cargo>-<data>.md`.
2. Antes de mapear um processo novo, contar quantos arquivos `*-processo-*.md` já
   existem na pasta do cliente — se já são 5 ou mais, avisar sobre o orçamento (regra 4)
   e confirmar se Vitor quer mesmo mapear mais um.
3. Se não tiver transcrição ainda: usar o template pra conduzir a call ao vivo, seção
   por seção (gatilho → steps → ferramentas → dores → automatizável).

---

## Fase 3 — Gerar a auditoria

Quando o usuário pedir o dossiê final:

1. Checar a regra 2 (insumo mínimo). Se faltar, parar e avisar o que falta.
2. Ler todo o conteúdo da pasta do cliente: `contexto-cliente.md`,
   `discovery/formulario-preenchido.md`, todos os `mapeamento-processos/*-processo-*.md`.
3. Ler `references/estrutura-dossie.md` e `references/matriz-priorizacao.md`.
4. Calcular a matriz de impacto × esforço pra cada processo mapeado (ver
   `matriz-priorizacao.md`), escrever `output/matriz-priorizacao.md`.
5. Escrever `output/dossie-auditoria.md` seguindo as 6 seções de `estrutura-dossie.md`,
   usando a matriz calculada pra priorizar o backlog e escolher as 2-4 iniciativas que
   ganham drill-down completo.
6. Gerar um arquivo intermediário `output/slides.json` com o conteúdo estruturado pros
   slides (ver formato no cabeçalho de `scripts/gerar_pptx.py`), depois rodar:
   ```
   python3 references/../scripts/gerar_pptx.py output/slides.json output/apresentacao.pptx
   ```
   Se o script falhar por falta do `python-pptx`, orientar `pip3 install --user python-pptx`
   e rodar de novo.
7. Fechar lembrando a regra 5: revisar antes de enviar ao cliente.
