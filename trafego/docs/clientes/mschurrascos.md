# M's Churrascos

Churrasco completo pra eventos em Florianópolis e região (casamentos, aniversários, corporativos, formaturas) — leva equipe, equipamentos, parrilla e pit smoker.

- **Conta Google Ads:** 205-714-4082 (ocid=8079263883)
- **Site:** https://mschurrascos.lovable.app (repo local `~/mschurrascos`, deploy só pelo botão **Publish** do Lovable — `git push` sozinho **não publica** o site; confirmado esperando 10min após push e o `index.html` ainda era o antigo).
- Âncoras do site pra sitelinks: `#inicio #servicos #diferenciais #sobre #instagram #orcamento`

**Rastreamento:** a conversão "Enviar formulário de lead" é detectada por carregamento de página (`/obrigado`) — esse tipo de ação **não tem rótulo/snippet próprio**, não adianta procurar um. A conversão "Contatos" vem do botão flutuante de WhatsApp (`WhatsAppFloat.tsx`, rótulo `AW-18007034008/1kjCCImWuIccEJiRtopD`).

**Estrutura (última checagem):** 1 campanha de Pesquisa ativa (SEARCH CHURRASCO, ~R$28/dia) com 10 palavras-chave em correspondência ampla e 1 RSA; 1 campanha Performance Max pausada (não gasta). Conta de baixo volume (~2.578 impr./mês) — critério de negativação: só entra o que é claramente intenção errada (aluguel de churrasqueira, receita/DIY, emprego, churrascaria/rodízio, açougue/atacado, franquia), não qualquer termo com 0 conversão.

**Pendência conhecida:** histórico de saldo/pagamento vencido na conta (já ocorreu, escalado pro suporte do Google em algum momento) — confirmar estado atual antes de assumir que está resolvido.

Para validar mudança no site: `curl -s https://mschurrascos.lovable.app/ | grep -o "gtag('config'[^;]*;"`.
