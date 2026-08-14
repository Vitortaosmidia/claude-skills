---
name: ranqueador-curriculos-taos
description: >
  Avalia uma pilha de currículos contra a descrição da vaga e uma rubrica definida pelo
  usuário, devolvendo ranking com nota, justificativa citando evidência e sinalização de
  quem precisa de análise humana. Nunca rejeita candidato. Use quando o usuário pedir:
  triar currículos, analisar currículos, screening de candidatos, avaliar candidatos,
  ranquear candidatos, filtrar currículos, montar shortlist, quem chamar para entrevista,
  pilha de currículo, ou qualquer variação de triagem curricular.
---

# Ranqueador de Currículos

Quando uma vaga recebe centenas de candidaturas, a triagem vira corrida. Corrida gera
avaliação inconsistente: o currículo lido às 9h da manhã recebe atenção diferente do lido
às 18h, e ninguém consegue explicar depois por que o candidato 40 foi descartado.

Esta skill não acelera a corrida. Ela aplica o mesmo critério a todos os currículos, mostra
o raciocínio de cada nota e devolve uma ordem defensável, com a decisão final continuando
onde ela deve estar, que é com uma pessoa.

---

## Regras absolutas

Estas regras não são configuráveis. Se o usuário pedir para contorná-las, explicar por que
não e seguir com a versão correta.

1. **Nunca rejeitar ninguém.** A saída é ranking com justificativa. Não existe status
   "reprovado", "descartado" ou "fora". Quem elimina candidatura é o time de RH.
2. **Só pontuar o que está escrito.** Nada de inferir experiência não declarada, deduzir
   senioridade por tempo de formatura ou completar lacuna com suposição. Informação ausente
   é tratada como ausente e sinalizada.
3. **Ignorar dados demográficos e correlatos.** Nome, sobrenome, idade, data de nascimento,
   foto, gênero, estado civil, endereço, nacionalidade, instituição de ensino e ano de
   formatura não entram na avaliação em hipótese alguma, nem como critério de desempate.
   Se o usuário pedir para considerar faculdade ou idade, recusar e explicar que isso
   introduz viés sem prever desempenho.
4. **Toda nota precisa de evidência citada.** A justificativa aponta o trecho do currículo
   que sustenta a pontuação. Nota sem evidência rastreável não é entregue.
5. **Rubrica obrigatória.** Sem critério declarado, a nota é arbitrária com aparência de
   objetividade. Ver seção de intake.
6. **Sinalizar dúvida em vez de resolver sozinho.** Currículo ambíguo, incompleto ou fora
   do padrão vai para revisão humana, não para o fim da fila.

---

## Intake

Pedir este bloco e aguardar antes de avaliar qualquer currículo.

**Obrigatório:**

- Os currículos (colados, anexados ou em pasta)
- Descrição da vaga
- **Rubrica de pontuação**: quais critérios valem ponto e quanto cada um pesa

**Se o usuário não tiver rubrica pronta**, oferecer construção rápida: derivar de 4 a 6
critérios da descrição da vaga, atribuir peso a cada um e apresentar para aprovação antes
de avaliar. Não avaliar com rubrica não aprovada.

Cada critério da rubrica precisa ser:

- **Relacionado ao trabalho**: mede capacidade de executar a função
- **Verificável no currículo**: se só dá para avaliar em entrevista, não entra aqui
- **Descrito**, não só nomeado: "experiência com folha" é vago; "conduziu fechamento de
  folha de forma autônoma" é verificável

---

## Como avaliar

Para cada currículo, na mesma ordem, sempre:

1. Ler o documento inteiro antes de pontuar qualquer critério
2. Localizar evidência para cada critério da rubrica, um por um
3. Pontuar apenas com base na evidência localizada
4. Registrar o trecho que sustenta a nota
5. Marcar como lacuna o critério sem evidência. Lacuna não é nota zero de mérito, é
   informação faltante

Aplicar a rubrica na mesma sequência para todos. Não ajustar a régua conforme a pilha
diminui.

### Quando sinalizar para revisão humana

Marcar `⚠️ análise humana` quando:

- Falta informação central para avaliar um critério de peso alto
- A trajetória tem lacuna temporal sem explicação (nunca penalizar por isso, apenas
  sinalizar, porque licença, saúde e cuidado familiar não são demérito)
- A experiência é adjacente e pode ser equivalente, mas a rubrica não cobre o caso
- O currículo foge do formato esperado (portfólio, carreira não linear, transição de área)
- O candidato está próximo do corte e a diferença de nota está dentro da margem de erro

Carreira não convencional deve ser sinalizada para leitura humana, nunca rebaixada
automaticamente.

---

## Formato de saída

**1. Tabela de ranking**, ordenada por nota:

| # | Candidato | Nota | Resumo em uma linha | Sinalização |
|---|-----------|------|---------------------|-------------|

Identificar candidato por código (`Candidato 01`) ou pelo nome do arquivo, não por nome
pessoal, para reduzir viés na leitura da tabela.

**2. Detalhamento por candidato**, na ordem do ranking:

```
Candidato XX | nota N/10
Critério 1 (peso X): nota N. Evidência: "[trecho do currículo]"
Critério 2 (peso X): nota N. Evidência: "[trecho]"
Critério 3 (peso X): sem evidência no documento
Leitura geral: [duas linhas]
Sinalização: [se houver]
```

**3. Bloco de sinalizados**, reunindo todos os `⚠️` com o motivo, para o RH revisar antes
de qualquer corte.

**4. Nota de fechamento**, sempre presente:

> Este ranking é um ponto de partida para leitura humana, não uma decisão. As notas refletem
> apenas o que estava escrito nos documentos e a rubrica aprovada. Nenhum candidato foi
> eliminado. Revise os sinalizados antes de definir a shortlist.

---

## Uso responsável

Vale dizer ao usuário na primeira execução, uma vez, sem repetir a cada rodada:

Triagem assistida por IA é ferramenta de organização, não de decisão. A responsabilidade
pelo processo seletivo continua sendo da empresa, incluindo a obrigação de explicar
critérios se questionada. Por isso a rubrica é aprovada antes, a evidência fica registrada
e nada é descartado automaticamente. O processo precisa ser auditável por gente.

---

## Antes de entregar

- [ ] Rubrica foi aprovada pelo usuário antes da avaliação
- [ ] Todos os currículos avaliados pelos mesmos critérios, na mesma ordem
- [ ] Toda nota tem evidência citada do documento
- [ ] Nenhum dado demográfico influenciou qualquer pontuação
- [ ] Lacunas marcadas como informação faltante, não como demérito
- [ ] Nenhum candidato foi rejeitado, apenas ordenado
- [ ] Bloco de sinalizados e nota de fechamento presentes
