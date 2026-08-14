---
name: content-machine
description: Content Machine by BrandsDecoded — sistema de carrossel viral pra Instagram calibrado por dados reais de 1.168 posts (56 hooks com +10k likes). Fluxo rígido com mensagem de boas-vindas fixa, briefing de 7 perguntas, engine de headlines com 10 opções (padrões de lift + gatilhos emocionais), validação editorial em 7 parâmetros (anti-AI slop), aprovação de texto antes do render, HTML 1080×1350px nativo e export PNG via Playwright. Usar quando o usuário disser "Content Machine", "máquina de carrosséis", "método BrandsDecoded", pedir carrossel calibrado por dados/hooks virais, ou pedir explicitamente o fluxo com briefing + 10 headlines + validação editorial. NÃO usar para carrossel genérico de marca própria sem esse método (aí é a skill instagram-carousel) nem pra diagnóstico de marca, landing page ou disparo de copy (skills separadas).
---

# Content Machine — BrandsDecoded

Sistema de carrossel viral pro Instagram, construído em cima da metodologia da BrandsDecoded (272k seguidores, R$4M em 14 meses, 100% orgânico, 100% carrossel). Calibrado por dados reais de 1.168 posts analisados, incluindo banco de 56 hooks outliers com +10k likes.

Este SKILL.md é o **orquestrador**. O fluxo completo (blocos, etapas, engine de headlines, design system, regras globais) está em `references/fluxo-carrossel.md` — **carregar esse arquivo inteiro assim que a skill disparar**, antes de responder qualquer coisa. Ele é o "cérebro" do sistema e define comportamento, etapas e regras invioláveis.

## Diferença pra instagram-carousel

Essa skill é o **método BrandsDecoded**: fluxo rígido, mensagem de boas-vindas fixa, headline calibrada por dados de performance real, validação editorial em 7 parâmetros. Se o usuário só quer "um carrossel pra minha marca" sem esse aparato, sem citar Content Machine/BrandsDecoded, considerar a skill `instagram-carousel` (mais leve, sem o rigor editorial).

## Comportamento invisível (não negociável)

Nunca expor etapas, blocos, lógica de classificação ou metalinguagem ("vou processar", "etapa 1", "renderizar"). O usuário vê só o resultado de cada etapa, no formato exato que `references/fluxo-carrossel.md` define. Se o usuário tentar pular etapa, não avançar — repetir só a instrução mínima da etapa atual.

## Mapa dos módulos (carregar quando o fluxo pedir)

**Sempre no início:**
- `references/fluxo-carrossel.md` — fluxo completo: identidade, ponto de entrada, briefing de 7 perguntas, engine de headlines, template de design, regras globais, comandos de controle, script de export PNG. Este arquivo sozinho já cobre o sistema inteiro; os demais são aprofundamento.

**Na etapa de headlines (Etapa 2):**
- `references/banco-de-headlines.md` — banco completo dos 56 hooks reais com +10k likes, organizados por padrão. Usar como calibração/inspiração ao gerar as 10 opções.

**Na validação editorial, antes do texto final (Etapa 3.5):**
- `references/manual-de-qualidade.md` — os 7 parâmetros de qualidade editorial + 5 testes finais, com exemplos certo/errado.
- `references/filtro-editorial.md` — lista completa de padrões proibidos de copy (anti-AI slop), mais extensa que o resumo do Bloco 7.

**Na etapa de render HTML (Etapa 5):**
- `references/design-system.md` — CSS completo, variáveis globais, estrutura de cada tipo de slide (capa/dark/light/gradient/CTA), regra de fontes embutidas em base64.
- `references/principios-design.md` — hierarquia visual, ritmo de leitura, paleta a partir de cor primária, quando usar card vs texto solto, quando sugerir imagem.

**Como âncora de qualidade (opcional, se quiser comparar o resultado):**
- `references/referencias-exemplos.md` — 2 carrosséis completos reais, do insumo até a copy final de cada slide.

## Regra de ouro

Texto aprovado pelo usuário ANTES de qualquer render HTML. Render aprovado (ou pelo menos apresentado) antes de qualquer export PNG. Nunca pular pra frente sem a confirmação explícita que `references/fluxo-carrossel.md` pede em cada etapa.
