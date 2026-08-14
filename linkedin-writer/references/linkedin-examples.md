# Exemplos Reais — Posts do Vitor

Bússola estilística definitiva. Estes são posts que o Vitor de fato publicou (ou aprovou pra publicação). Estude o comprimento de frase, a quebra de linha, o ritmo — e as edições que ele fez em cima do rascunho original, que mostram exatamente onde a IA erra por padrão.

---

## Exemplo 1 — How-to técnico, sem CTA de diagnóstico (publicado 13/08/2026)

**Formato:** how-to, público dev/builder — não é ICP Taos AI, sem CTA de diagnóstico
**Recurso:** plugin open source de terceiro (Jesse Vincent/obra), autoria explicitamente atribuída

```
Você descreve o problema. 40 minutos depois, tem um código pronto, testado, funcionando perfeitamente. Só que resolvendo um problema que não era o seu.

Isso acontece porque a IA começa a escrever na primeira mensagem, sem perguntar, sem validar hipótese, sem confirmar o que você realmente quis dizer.

O Claude Code faz isso por padrão. E o Superpowers, plugin open source de Jesse Vincent, conserta.

São 14 skills que obrigam o Claude a seguir um processo antes de encostar em qualquer arquivo. Como usar:

1. Instala a skill

Copia github.com/obra/superpowers, cola no seu Claude Code (ou Codex) e escreve: "instale isso pra mim". Ele lê o repositório e se instala sozinho. Você não precisa ler documentação nenhuma.

2. Usa nesse padrão em vez do seu prompt cru

Superpowers Brainstorming

[seu prompt aqui]

Depois crie o plano com Write Plans e execute tudo com Subagent Driven Development. É isso. Três skills encaixadas numa mensagem só.

3. O que acontece quando você dá Enter

Ele não escreve uma linha de código. Ele explora o projeto e começa a te perguntar. Uma pergunta por vez.

"De onde vem a evidência pra decidir isso?"
"Qual é a dor que motiva isso hoje?"

Propõe 2 ou 3 abordagens diferentes, escreve a spec, se autorevisa, e te devolve em markdown pra aprovar.

Você aprova, pede mudança, ou reprova. Antes de existir código.

4. Aprovou? Solta a rédea

Execute tudo. A partir de agora não me pergunte nada. Me entregue pronto, validado e testado.

E ele roda. Duas, cinco, vinte horas se precisar, testando cada etapa, até o plano acabar.

A troca é essa: 10 minutos conversando antes, pra não gastar 2 horas desfazendo depois.

As outras 11 skills cobrem debug sistemático, TDD, code review e git worktrees. Tudo gratuito.

github.com/obra/superpowers

Testa e me conta o resultado nos comentários.
```

### O que o Vitor mudou no rascunho (aplicar sempre)
- **Abriu pela cena, não pelo diagnóstico.** Rascunho começava em "Claude Code começa a escrever código na primeira mensagem". Versão final abre no resultado concreto e só depois explica a causa.
- **Zero blocos de código.** LinkedIn não renderiza monospace — o boilerplate técnico virou texto corrido.
- **Zero setas →.** Viraram frase e parágrafo.
- **Cortou piada/gíria da fonte**, manteve só o miolo técnico reproduzível.
- Manteve o boilerplate exato (o "Superpowers Brainstorming [prompt] / Write Plans / Subagent Driven Development") porque é o artefato copiável — sem ele o post vira elogio genérico a um plugin.

---

## Exemplo 2 — Isca digital com DM automática (publicado 02/07/2026)

**Formato:** isca digital, lista de processos
**Mecânica:** comenta palavra-chave → DM com link → CTA final aponta pro diagnóstico Taos

```
Mapeei os 8 processos que mais travam empresas de 50 a 500 funcionários.

São os mesmos que aparecem em toda implementação de automação que a gente faz.

Onboarding de colaborador que depende de e-mail manual.
Proposta que demora 2 dias porque precisa de aprovação de 3 pessoas.
Relatório de sexta que alguém passa 4 horas montando na planilha.

Documentei cada um com o que a automação faz, e o tempo médio recuperado.

Se a sua empresa tem entre 50 e 500 funcionários, é provável que pelo menos 3 desses processos estejam acontecendo agora.

Comenta PROCESSOS aqui e eu mando o link direto no inbox.

(É uma página no Notion, acesso gratuito, sem formulário.)
```

### Por que funciona
- Hook é uma frase só, sem "hoje vou falar sobre".
- Lista de exemplos concretos, cada um em linha própria, sem bullet nem seta — narrativa corrida mesmo sendo lista.
- Filtro explícito de ICP embutido ("50 a 500 funcionários") — exclui quem não é lead qualificado em vez de tentar agradar todo mundo.
- CTA claro, mecânica simples (comentário → DM), sem fricção de formulário.

---

## Padrões que se repetem nos dois

1. **Frase curta, 8-12 palavras.** Nenhuma frase passa de ~20 palavras sem quebrar.
2. **Cada pensamento novo = linha nova.** Parágrafo de 1-2 frases, respiração visual.
3. **Zero travessão.** Nenhum dos dois usa —, em lugar nenhum.
4. **Zero "não é X, é Y".**
5. **Abertura pela cena/resultado, nunca pelo diagnóstico ou pela lista de tópicos.**
6. **CTA muda com o público:** dev/builder fecha em "testa e conta o resultado"; ICP Taos AI fecha em comentário + DM + diagnóstico.
7. **Setas/bullets só em formato de lista explícita (isca digital), nunca em narrativa how-to.**
