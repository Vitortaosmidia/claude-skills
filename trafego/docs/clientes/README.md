# Clientes — visão geral

O mapeamento técnico (conta de anúncio, credencial de venda) fica em `contas.json` (Meta Ads) e `vendas-contas.json` (Hotmart/Kiwify/Greenn) na raiz do projeto — sempre a fonte de verdade pros IDs. Este diretório guarda o **contexto operacional** que não cabe num JSON: histórico, pendências, particularidades de cada conta.

Clientes de Meta Ads + venda direta (infoprodutos/concursos) já têm scripts prontos aqui (`src/report.js`, `src/vendas.js`): Gaby no Tribunal, Gabaritando, Dra Tatiana (CA1/CA2), Comando Concursos, Beto, Filipe.

Clientes de **Google Ads** (sem script próprio neste repo ainda — análise hoje é via navegador/UI, ver `docs/GOTCHAS-TECNICOS.md`):

| Cliente | Conta Google Ads | Arquivo |
|---|---|---|
| M's Churrascos | 205-714-4082 | [mschurrascos.md](mschurrascos.md) |
| Mapas Pedagogia | 151-036-0650 | [mapas-pedagogia.md](mapas-pedagogia.md) |
| Dra Tatiana Denck | 469-815-7403 | [dratatiana-google-ads.md](dratatiana-google-ads.md) |
| Sítio do Alto | 482-451-6233 | [sitiodoalto.md](sitiodoalto.md) |

Login de todas: `taosmidia@gmail.com`.

**Outras plataformas de anúncio:**
- **ChatGPT Ads (OpenAI Ads Manager):** conta própria da TAOS Mídia (`Taos midia ltda`, `adacct_6a74d3b7085c81978d7038d91590c072`, BRL). Chave em `.env` (`OPENAI_ADS_API_KEY_*`). Produto muito recente (beta maio/2026) — antes de criar/editar campanha, ler `.claude/skills/chatgpt-ads/SKILL.md` (doc completa da API) em vez de confiar em conhecimento genérico sobre a plataforma, que pode estar desatualizado.

**Clientes sem reconciliação de venda real possível (confirmado):**
- Comando Concursos: plataforma Tutory não libera API.
- Dra Tatiana: atendimento médico, não vende por infoproduto/plataforma de pagamento.

**Aguardando credencial/documentação:**
- Mapas Pedagogia → Eduzz (checkout `chk.eduzz.com` conhecido, falta credencial de API).
- Guilherme Fonseca → Greenn (credencial recebida, mas a API não tem doc pública — falta pegar a URL/formato certo direto no painel do cliente).
