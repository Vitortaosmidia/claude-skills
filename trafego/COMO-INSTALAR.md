# Skill de Tráfego (Meta Ads) — instalação

## O que é
Skill de Claude que analisa conta de Meta Ads de infoproduto low-ticket/perpétuo: lê os dados,
cruza com a venda real da plataforma de pagamento, diagnostica o funil pelo Grimório dos Perpétuos,
diz o que escalar/pausar/testar e (com as ferramentas) cria/edita campanha.

## Projeto base
Os scripts, o `contas.json` e os docs vivem em `~/Projetos/gestor-trafego`
(repo `andreoliveiras/gestor-trafego`). Pra atualizar: `git -C ~/Projetos/gestor-trafego pull`.

Esta skill guarda uma cópia de leitura em `docs/` (METODOLOGIA, GOTCHAS-TECNICOS, clientes,
contas.json, vendas-contas.json) e o grimório em `grimorio/`, pra funcionar fora do projeto.

## Setup
1. `.env` na raiz do projeto (gitignored):
   - `META_ACCESS_TOKEN` — System User Token de longa duração (`ads_read` pra analisar,
     `ads_management` pra criar campanha).
   - Credenciais de venda, uma por cliente (Hotmart/Kiwify/Greenn) — nomes mapeados em
     `vendas-contas.json`. Só preencha as que for usar.
2. Node 18+ (usa `fetch` nativo). Sem dependência a instalar.
3. `npm run contas` confere se o token enxerga as contas.

## Regra fixa: token, não MCP
Puxar dado sempre pelos scripts do projeto (ou `curl` na Graph API) usando o token do `.env`.
**Não usar os MCP tools `meta-ads` / `facebook-ads`.**

## Comandos
```bash
npm run contas                                                    # act_ids do token
npm run relatorio                                                 # todas as contas, 7d, campanha
node src/report.js --cliente "Nome" --nivel ad --preset last_14d
node src/vendas.js --cliente "Nome" --since 2026-08-01 --until 2026-08-07
```

## Sem as ferramentas (chat/app do Claude)
Modo "cola os números": cole o export do gerenciador e a skill aplica todo o método
(análise, diagnóstico, plano). Criar campanha exige as ferramentas.

## Skill irmã
`chatgpt-ads` — API de anúncios do ChatGPT (OpenAI Ads Manager). Ler antes de criar/editar lá.
