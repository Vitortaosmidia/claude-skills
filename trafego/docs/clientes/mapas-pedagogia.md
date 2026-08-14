# Mapas Pedagogia

Cliente TAOS ativo (~R$1.500/mês, tráfego pago). Responsáveis do lado TAOS: Vitor + André. Contato do cliente: Stefany.

- **Google Ads:** conta 151-036-0650
- **Meta Ads:** já roda, ID ainda não registrado em `contas.json` — confirmar com o André antes de assumir um.
- **Site:** `mapaspedagogia.com` (WordPress). Página de vendas do impresso: `/impresso-mp/`
- **GTM:** `GTM-NP5JP4R` (trocado de `GTM-N74PQBG`, que estava vazio/0 tags). Tem Vinculador de Conversões (gclid), Remarketing Google Ads `AW-11011660904` e GA4 `G-ZRWY4XCX4N`.
- **Cache:** LiteSpeed na Hostinger, TTL 7 dias — nenhum purge pelo WordPress invalida página cacheada. Pra validar mudança: query string única (`?cb=123`) e checar header `x-litespeed-cache: miss`. Purge de verdade só pelo hpanel da Hostinger ou reeditando a página.
- **Checkout:** Eduzz — `chk.eduzz.com/69K1KQN3WO` e `sun.eduzz.com/R9JJ8XXY9X`. IDs de produto: 3013576 (COMBO Impresso+Legis), 2922271 (COMBO Completo PDF), 1705311 (Combo Legislações), 1071241 (200 Questões), 2806605/2806602 (PND).
- **Armadilha do pixel de conversão Eduzz:** vem marcado pra disparar em 4 momentos (checkout, obrigado cartão, obrigado boleto, visualização boleto) — só "Página de Obrigado (Cartão)" é compra confirmada. No boleto, o evento dispara na **emissão**, não no pagamento. Deixar os outros marcados infla a conversão gravemente.
- **Planilha de vendas:** alimentada por n8n, Drive "N8N - Mapas Pedagogia". Controle de criativos Meta (CV01–CV33): Drive "Controle de Criativos - MAPAS PEDAGOGIA".

**Números (jun+jul/2026):** 176 vendas, R$29.345, ticket médio R$166,73 (~2,9 vendas/dia). Dois produtos = 56% da receita (COMBO Impresso+Legislações R$247, COMBO Completo R$157). PND já gera 8,7% da receita sem campanha dedicada — eixo sazonal desatendido, oportunidade não explorada.

**Estado da conta Google Ads na última checagem:** zerada (nenhuma campanha ativa), meta "Compra" com 8 ações de conversão em erro e 0 compras registradas — precisa retomar. Ver `docs/GOTCHAS-TECNICOS.md` (seção YouTube Ads) antes de montar campanha de vídeo — Video Action Campaign não existe mais, é Demand Gen.
