# Dra Tatiana Denck — Google Ads

Endocrinologista (menopausa, tireoide, diabetes, emagrecimento). Conta Google Ads: 469-815-7403.

**Nota importante:** Dra Tatiana também tem duas contas de **Meta Ads** (CA1 `act_182390821287326`, CA2 `act_338330671856986`, ver `contas.json`) — não vende por infoproduto/plataforma de pagamento (atendimento médico), então não tem entrada em `vendas-contas.json`. **Sempre conferir o saldo do Meta Ads** — o saldo dela some com frequência e pausa anúncio sem aviso prévio.

**Dois sites diferentes nas campanhas do Google Ads ao mesmo tempo:**
- `dratatiana.lovable.app` — site novo (React/Vite/Lovable, repo `~/dratatiana`, branch main direto). Usado nas campanhas de Menopausa, Tireoide e Diabetes — é onde 100% do gasto real acontece.
- `dratatianadenckgoncalves.com.br` — site antigo (WordPress/Elementor). Sem nenhuma tag do Google Ads instalada, mas **não é problema ativo**: as 3 campanhas que apontam pra lá estão pausadas (0 impr./cliques/gasto). Só relevante se alguém reativar essas campanhas.

**Bug corrigido (site novo):** o `gtag.js` carregava com `id=G-J3505QDJ0L` (propriedade GA4 inválida) — isso quebra o carregamento da lib inteira, então o `AW-633367242` (configurado logo depois) também nunca disparava, mesmo sendo um ID válido. Corrigido trocando o id do script pra `AW-633367242` em `index.html`, publicado.

**Ainda pendente:**
- GA4 (`G-J3505QDJ0L`) continua sem funcionar — provavelmente precisa recriar a propriedade e trocar o ID.
- 16 ações de conversão na conta, 4 duplicadas pra "contato" — vale um cleanup, não bloqueia nada.

Ver `docs/GOTCHAS-TECNICOS.md` pra como validar disparo de conversão de verdade (não confiar em status "Inativo" sozinho).
