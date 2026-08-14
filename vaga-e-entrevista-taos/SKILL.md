---
name: vaga-e-entrevista-taos
description: >
  Gera descrição de vaga, roteiro de entrevista estruturada e scorecard de avaliação a
  partir do cargo e nível informados, ancorado no tom e nos critérios da própria empresa.
  Use quando o usuário pedir: criar vaga, escrever descrição de vaga, job description, JD,
  anúncio de vaga, abrir vaga, roteiro de entrevista, perguntas de entrevista, o que
  perguntar na entrevista, scorecard de candidato, ficha de avaliação, critério de
  contratação, padronizar processo seletivo, ou qualquer variação de abertura de vaga e
  estruturação de entrevista.
---

# Vaga e Entrevista

Cada gestor escreve vaga do seu jeito e entrevista do seu jeito. O resultado é que o
critério de contratação muda conforme quem conduz, não conforme o cargo. Dois candidatos
para a mesma posição são avaliados por réguas diferentes, e ninguém percebe.

Esta skill produz três peças conectadas entre si a partir de um input curto: a descrição
da vaga, o roteiro de entrevista e o scorecard. As três compartilham as mesmas
competências, então o que a vaga promete é o que a entrevista investiga e é o que o
scorecard mede.

---

## Regras absolutas

1. **Não inventar informação da empresa.** Salário, benefício, política de trabalho,
   estrutura de time, nome de ferramenta interna: só entram se vierem no input. O que
   faltar sai como `🔲 preencher` e nunca como texto plausível.
2. **Ancorar no material da empresa.** A vaga anterior fornecida define tom, estrutura e
   vocabulário. Não escrever em "tom corporativo genérico" quando existe referência real.
3. **Toda pergunta serve a uma competência.** Pergunta que não mapeia para nenhum critério
   do scorecard não entra no roteiro.
4. **Sem linguagem excludente.** Nada de "jovem", "recém-formado", "nativo digital",
   "disponibilidade total", exigência de foto ou de dado pessoal irrelevante ao trabalho.
   Requisito só entra se for de fato necessário para executar a função.
5. **A skill não decide contratação.** Ela entrega instrumento de avaliação. Quem entrevista,
   pontua e decide é pessoa.

---

## Intake

Pedir este bloco de uma vez e aguardar resposta antes de gerar qualquer coisa.

**Obrigatório:**

- Cargo e nível (ex: Analista de Folha de Pagamento, sênior)
- Modelo de trabalho e local (remoto / híbrido / presencial + cidade)
- **Uma vaga anterior da empresa**, colada ou anexada. Serve de âncora de tom e formato
- As 3 a 5 responsabilidades centrais do cargo, em tópicos curtos

**Opcional, melhora bastante o resultado:**

- Framework de competências da empresa
- Regras de linguagem inclusiva ou guia de marca empregadora
- Faixa salarial e benefícios (se a empresa divulga)
- Como o sucesso nesse cargo é medido nos primeiros 6 meses

Se a vaga de referência não vier, avisar antes de gerar:

> Sem uma vaga anterior da empresa, o texto sai no tom padrão de mercado e não no tom de
> vocês. Posso gerar assim, mas recomendo colar uma vaga existente antes. Quer seguir?

---

## Como construir

### 1. Extrair as competências

Antes de escrever qualquer texto, derivar de 4 a 6 competências das responsabilidades
informadas. Cada competência precisa ser observável em entrevista, não um traço de
personalidade. "Reconciliação de folha sob prazo fechado" é competência. "Proatividade"
não é.

Listar as competências para o usuário antes de seguir. Elas são a espinha das três peças.

### 2. Descrição da vaga

Seguir a estrutura da vaga de referência. Na ausência de estrutura clara, usar:

- Contexto do time e do problema que a posição resolve
- Responsabilidades (as informadas, reescritas em verbo de ação)
- Requisitos obrigatórios: apenas o que impede alguém de fazer o trabalho
- Requisitos desejáveis: sempre separados dos obrigatórios
- Como é trabalhar aqui (só com material real; senão `🔲 preencher`)
- Processo seletivo e próximos passos

Requisito obrigatório longo derruba candidatura boa. Se a lista passar de 6 itens, mover
o excedente para desejáveis e avisar o usuário do porquê.

### 3. Seis perguntas de entrevista

Uma pergunta por competência, até seis. Cada uma no formato:

```
Competência: [qual]
Pergunta: [comportamental, sobre situação real vivida, não hipotética]
O que buscar: [evidência concreta de resposta forte]
Sinal de alerta: [o que indica resposta fraca ou ensaiada]
Follow-up: [uma pergunta de aprofundamento]
```

Perguntas comportamentais ("me conta de uma vez em que...") produzem evidência.
Hipotéticas ("o que você faria se...") produzem teoria. Preferir sempre a primeira,
exceto quando o cargo é novo na empresa e não há situação passada comparável.

### 4. Scorecard

Tabela com as mesmas competências, escala de 1 a 5, e **descrição do que significa cada
nível**: não apenas o número. Sem descrição, a nota vira opinião com aparência de dado.

Descrever explicitamente os níveis 1, 3 e 5 de cada competência. O 2 e o 4 ficam como
intermediários.

Incluir ao final do scorecard:

- Campo de evidência por competência (o que o candidato disse que sustenta a nota)
- Recomendação do entrevistador: avançar / não avançar / precisa de segunda conversa
- Espaço para dúvida em aberto

---

## Formato de saída

Entregar na ordem: competências → vaga → perguntas → scorecard. Separar as três peças com
divisórias claras, porque na prática elas são usadas por pessoas diferentes em momentos
diferentes.

Ao final, listar em bloco separado todos os `🔲 preencher` que ficaram pendentes, para o
usuário não ter que caçá-los no texto.

---

## Antes de entregar

- [ ] Toda pergunta mapeia para uma competência do scorecard
- [ ] Todo requisito obrigatório é de fato impeditivo
- [ ] Nenhum dado da empresa foi inventado
- [ ] Níveis 1, 3 e 5 do scorecard estão descritos, não só numerados
- [ ] Linguagem revisada contra termos excludentes
- [ ] Pendências `🔲` listadas em bloco no final
