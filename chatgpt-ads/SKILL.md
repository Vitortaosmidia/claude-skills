---
name: chatgpt-ads
description: Referência completa da API de anúncios do ChatGPT (OpenAI Ads Manager) — autenticação, hierarquia Campaign > Ad Group > Ad, criação de campanhas (CPM/CPC/oCPC), product feeds, conversões (Pixel + Conversions API), targeting geográfico, Bulk API e insights. Use sempre que for criar, editar, pausar ou analisar anúncios/campanhas no ChatGPT Ads, configurar pixel/conversão de um cliente, ou responder dúvidas sobre a API da OpenAI para anúncios (api.ads.openai.com). Lançado em beta self-serve em maio/2026.
---

# ChatGPT Ads (OpenAI Ads Manager) — Referência da API

> Fonte: `https://developers.openai.com/ads` (export completo em `/ads/llms-full.txt`). Consulte o changelog no fim deste doc — é um produto em beta, campos podem mudar.

## 0. Setup

- **Base URL:** `https://api.ads.openai.com/v1`
- **Auth:** `Authorization: Bearer $OPENAI_ADS_API_KEY` em todo request. Cada chave é escopada a **uma única conta de anúncios** — issue em Settings tab do [Ads Manager](https://ads.openai.com).
- **Chave da TAOS:** vive em `.env` como `OPENAI_ADS_API_KEY` (nunca commitar). Conta confirmada: `Taos midia ltda`, `adacct_6a74d3b7085c81978d7038d91590c072`, moeda BRL, timezone `America/Sao_Paulo`, site `taosmidia.com`, review `approved`.
- Content-Type `application/json` na maioria dos endpoints. Upload aceita também `multipart/form-data`.
- Confirme sempre com `GET /ad_account` antes de criar recursos — retorna `id`, `name`, `url`, `status`, `timezone`, `currency_code`, `review.status`. A conta só serve anúncios com `review.status: "approved"`.

## 1. Hierarquia de recursos

```
Campaign (budget, schedule, targeting, bidding_type)
  └─ Ad Group (bidding_config, context_hints, product_set)
       └─ Ad (creative: chat_card ou product_ad_template)
```

Para o anúncio aparecer: campaign + ad_group + ad precisam estar `active` **e** o ad precisa `review_status: "approved"` (review demora minutos; estados: `in_review`, `rejected`, `approved`). Recomendação: crie tudo como `paused`, valide, depois ative.

## 2. Fluxo mínimo (Quickstart)

1. **Confirmar conta:** `GET /ad_account`
2. **Upload de criativo:** `POST /upload` com `{"image_url": "..."}` (ou multipart) → retorna `file_id`
3. **Criar campanha:** `POST /campaigns`
   ```json
   {
     "name": "Spring launch",
     "status": "active",
     "budget": { "lifetime_spend_limit_micros": 25000000 }
   }
   ```
   → retorna `id` (`cmpn_...`)
4. **Criar ad group:** `POST /ad_groups`
   ```json
   {
     "campaign_id": "cmpn_101",
     "name": "US English",
     "status": "active",
     "context_hints": ["productivity", "team collaboration"],
     "bidding_config": { "billing_event_type": "impression", "max_bid_micros": 60000 }
   }
   ```
   → retorna `id` (`adgrp_...`)
5. **Criar ad:** `POST /ads`
   ```json
   {
     "ad_group_id": "adgrp_301",
     "name": "Planner launch card",
     "status": "active",
     "creative": {
       "type": "chat_card",
       "title": "Try the new workspace planner",
       "body": "Coordinate tasks, docs, and meetings in one place.",
       "target_url": "https://example.com/workspace-planner",
       "file_id": "file_901"
     }
   }
   ```
6. **Insights:** `GET /ads/{ad_id}/insights?time_granularity=daily&limit=7`

**Micros:** valores monetários são em milionésimos da unidade principal (BRL). `max_bid_micros: 60000` = R$0,06 por evento. `lifetime_spend_limit_micros` mínimo é `1000000` (R$1,00).

## 3. Campaigns

`POST /campaigns` — campos:

| Campo | Tipo | Obrigatório | Notas |
|---|---|---|---|
| `name` | string | Sim | 3–1000 chars |
| `description` | string | Não | |
| `start_time` / `end_time` | integer (unix) | Não | Se omitir `start_time`, começa imediatamente |
| `status` | string | Sim | `active` ou `paused` |
| `budget.lifetime_spend_limit_micros` | integer | Sim | Mínimo `1000000` |
| `mode` | string | Não | `product_feed` para campanha de catálogo |
| `bidding_type` | string | Não | `impressions` (default), `clicks`, `conversions` |
| `conversion_event_setting_ids` | string[] | Não | Exatamente 1 ID, obrigatório se `bidding_type: conversions` |
| `targeting.locations.include` | object[] | Não | `[{"id": "2000043"}]` — ver seção Targeting |

Update é `POST /campaigns/{id}` (não PATCH/PUT), todos os campos opcionais. **Não dá pra mudar `bidding_type` nem `conversion_event_setting_ids` depois de criado.**

Ações dedicadas: `POST /campaigns/{id}/activate|pause|archive` (archive é irreversível).

## 4. Ad Groups

`POST /ad_groups`:

| Campo | Obrigatório | Notas |
|---|---|---|
| `campaign_id` | Sim | |
| `name` | Sim | 3–1000 chars |
| `status` | Sim | `active`/`paused` |
| `context_hints` | Não | Array de strings livres (público/contexto onde o anúncio é relevante) |
| `bidding_config.billing_event_type` | Sim | `impression` p/ campanha CPM; `click` p/ CPC **e** oCPC |
| `bidding_config.max_bid_micros` | Sim | Mín. `1`. Em oCPC é o **CPA bid**, não o CPC |
| `product_set` | Não | Só para product-feed; filtros de produto |

Ações: `POST /ad_groups/{id}/activate|pause|archive`.

## 5. Ads

`POST /ads`:

| Campo | Obrigatório | Notas |
|---|---|---|
| `ad_group_id` | Sim | |
| `name` | Sim | Uso interno, não aparece pro usuário |
| `creative.type` | Sim | `chat_card` ou `product_ad_template` |
| `creative.title` | Sim | 3–50 chars |
| `creative.body` | Sim | Máx 100 chars |
| `creative.target_url` | Para `chat_card` | URL de destino |
| `creative.file_id` | Para `chat_card` | Vem de `POST /upload` |
| `creative.price` | Não | Texto livre ou `{{product.price}}` em template |
| `status` | Sim | `active`/`paused` |

`review_status`: `in_review` → `approved`/`rejected`. Se rejeitado, editar o ad reenvia pra revisão. Políticas: `openai.com/policies/ad-policies/`.

Ações: `POST /ads/{id}/activate|pause|archive`.

## 6. Files (upload de criativo)

`POST /upload`:
- Via URL: `{"image_url": "https://..."}` → `{"file_id": "file_901"}`
- Via arquivo local: multipart `-F "file=@imagem.png"`
- Favicon da conta: `purpose: "account_favicon"`, imagem mín. 128×128px, depois `POST /ad_account/brand` com `favicon_file_id`. A conta só serve ads com brand review `approved`.

## 7. Bidding: CPM / CPC / oCPC

| Goal | `bidding_type` | Como paga | Otimiza para |
|---|---|---|---|
| Reach/awareness | `impressions` | Por 1000 impressões | Entrega ampla |
| Tráfego/engajamento | `clicks` | Por clique válido | Cliques de gente propensa a engajar |
| Conversão (oCPC) | `conversions` | Por clique válido (billing não muda!) | Cliques propensos à conversão escolhida |

**oCPC** (open beta): `bidding_type: "conversions"` + `conversion_event_setting_ids: ["ces_123"]` (exatamente 1 evento padrão ativo — não pode ser custom). Ad group precisa `billing_event_type: "click"`, `max_bid_micros` = CPA bid. Requer conversion tracking configurado (Pixel e/ou Conversions API) e "Conversion bidding" habilitado na conta (senão `403 Conversion bidding is not enabled`). Não dá pra converter campanha CPM/CPC existente em oCPC, nem trocar o evento depois de criada — tem que criar campanha nova.

## 8. Targeting geográfico

`GET /geo_lookup/search?q=São Paulo&limit=5` → retorna `id`, `type` (`country`/`region`/`dma`), `name`, `country_code`, `region_code`. Usa esses IDs em `targeting.locations.include: [{"id": "..."}]` na criação da campanha. Sem targeting = todas as localizações disponíveis. CSV completo: `developers.openai.com/ads/openai-geotargets.csv`.

## 9. Conversões (Pixel + Conversions API)

Fluxo de setup (precisa estar habilitado na conta; se `404 Not found` em `/conversions/pixels` ou `/conversions/api_keys`, contatar o representante OpenAI):

1. **Criar pixel:** `POST /conversions/pixels` `{"name": "...", "client_type": "web", "automatic_advanced_matching_enabled": true}` → retorna `id` (`clidsrc_...`, usar em `source_ids`) e `pixel_id` (usar no SDK/imagem/API).
2. **Criar chave server-side:** `POST /conversions/api_keys` `{"name": "..."}` → retorna `api_key` (guardar em secret manager, nunca em browser).
3. **Definir evento de conversão:** `POST /conversions/event_settings` `{"name": "Purchases", "event_type": "order_created", "attribution_window_days": 30, "source_ids": ["clidsrc_123"]}` → retorna `id` (`ces_...`, usar em `conversion_event_setting_ids` da campanha oCPC).

### Eventos suportados (`event_type`)

| Evento | Data shape | Uso |
|---|---|---|
| `page_viewed` | `contents` | Carregou página importante |
| `contents_viewed` | `contents` | Viu produto/conteúdo específico |
| `items_added` | `contents` | Adicionou ao carrinho |
| `checkout_started` | `contents` | Iniciou checkout |
| `order_created` | `contents` | Compra concluída |
| `lead_created` | `customer_action` | Enviou formulário de lead |
| `registration_completed` | `customer_action` | Completou cadastro |
| `appointment_scheduled` | `customer_action` | Agendou reunião/demo |
| `subscription_created` | `plan_enrollment` | Assinatura paga iniciada |
| `trial_started` | `plan_enrollment` | Trial iniciado |
| `app_installed` / `app_opened` | `customer_action` | Só via Conversions API, `action_source: "mobile_app"` |
| `custom` | `custom` | Evento fora da taxonomia padrão — **não pode ser meta de oCPC** |

Valores monetários em inteiros na menor unidade da moeda (ex: `2599` = R$25,99 com `currency: "BRL"`).

### JavaScript Pixel (browser)

Instalar no `<head>` de toda página que mede conversão:

```html
<script>
  (function (w, d, s, u) {
    if (w.oaiq) return;
    var q = function () { q.q.push(arguments); };
    q.q = [];
    w.oaiq = q;
    var js = d.createElement(s);
    js.async = true;
    js.src = u;
    var f = d.getElementsByTagName(s)[0];
    f.parentNode.insertBefore(js, f);
  })(window, document, "script", "https://bzrcdn.openai.com/sdk/oaiq.min.js");
  oaiq("init", { pixelId: "<PIXEL_ID>" });
</script>
```

Disparar evento: `oaiq("measure", "order_created", {type: "contents", amount: 2599, currency: "BRL"})`.

Custom: `oaiq("measure", "custom", {type: "custom"}, {custom_event_name: "quote_requested"})`.

Consentimento: `oaiq("consent", false)` antes do init se precisar opt-in; `oaiq("consent", true)` depois de consentido.

CSP necessária: `script-src https://bzrcdn.openai.com`, `connect-src https://bzr.openai.com https://bzrcdn.openai.com`, `img-src https://bzr.openai.com`.

Múltiplos pixels na mesma página: `oaiq("init", {pixelId: "A"})` + `oaiq("init", {pixelId: "B"})`; `measure` manda pra todos os inicializados, `measureSingle` manda só pra um.

### Conversions API (server-side, mais confiável que o pixel)

```bash
curl -X POST "https://bzr.openai.com/v1/events?pid=<PIXEL_ID>" \
  -H "Authorization: Bearer <CONVERSIONS_API_KEY>" \
  -H "Content-Type: application/json" \
  --data '{
    "validate_only": false,
    "events": [{
      "id": "order_12345",
      "type": "order_created",
      "timestamp_ms": 1773892800000,
      "action_source": "web",
      "source_url": "https://loja.com/checkout/confirmacao",
      "user": { "email_sha256": "...", "ip_address": "...", "user_agent": "..." },
      "data": { "type": "contents", "amount": 2599, "currency": "BRL", "contents": [{"id": "sku_123", "quantity": 1}] }
    }]
  }'
```

Batch até 1000 eventos (se 1 falhar, o batch inteiro falha). `timestamp_ms` deve estar nos últimos 7 dias e no máx 10 min no futuro. Campos de `user` (todos opcionais, hash SHA-256 minúsculo p/ email/external_id, resto em texto puro — **nunca** enviar email/telefone cru): `email_sha256`, `external_id_sha256`, `country`, `city`, `zip_code`, `ip_address`, `user_agent`, `obref` (cookie `__obref` do pixel, sem hash).

Dedupe entre pixel e API: reusar o mesmo `id`/`event_id` nos dois lados + mesmo Pixel ID.

Fallback sem JS: **Image tag** 1×1 em `<img src="https://bzr.openai.com/v1/sdk/events?pid=<PIXEL_ID>&event=order_created&data[type]=contents&data[amount]=2599&data[currency]=BRL">`.

## 10. Product Feeds (catálogo)

- Feed em si (upload SFTP, schema) é configurado no **Ads Manager UI** (`ads.openai.com` → Feeds), a API pública não cria/lista feeds — só usa o `product_feed_id` já linkado.
- Schema: mesmo do product feed padrão da OpenAI Commerce + `is_ads_eligible: true` por produto (não confundir com `is_ads_enabled`, que não existe).
- Campanha: `POST /campaigns` com `mode: "product_feed"` + `product_feed_id`.
- Ad group herda o feed automaticamente; `product_set.filters` (campo/operador `in|gt|gte|lt|lte`/valores) pra restringir produtos, ex. por `brand`, `price`, `star_rating`.
- Ad: 1 `product_ad_template` por ad group, título/body com tokens `{{product.title}}`, `{{product.body}}`, `{{product.price}}` — sem `file_id`/`target_url` (vêm do feed).
- oCPC funciona igual em product feed (open beta).
- Insights com `segments[]=product` pra performance por SKU.

## 11. Insights (relatórios)

Endpoints por escopo: `GET /ad_account/insights`, `/campaigns/{id}/insights`, `/ad_groups/{id}/insights`, `/ads/{id}/insights`.

Parâmetros principais:
- `time_granularity`: `hourly|daily|monthly|none` (default `daily`)
- `aggregation_level`: `ad_account|campaign|ad_group|ad` — nível da linha (dentro do escopo do endpoint)
- `time_ranges[]`: JSON `{"type":"unix_range","start":...,"end":...}` (ou `date_range`/`hour_range` com timezone local)
- `fields[]`: nomes canônicos, ex. `campaign.id`, `campaign.name`, `campaign.spend`, `ad.clicks`, `metadata.readable_time`
- `filters[]`: `{"field":"campaign.id","operator":"IN","value":["cmpn_101"]}` (operadores `IN`, `GREATER_THAN`, `LESS_THAN`)
- `sort[]`: `{"field":"ad.clicks","direction":"desc"}`
- `segments[]`: no máx 1 de `product|country|device` — quebra extra por linha
- `includes[]`: `zero_impression_items` ou `zero_impression_products` (linhas com zero impressão)
- `limit` (1–2000, default 20), `after`/`before` (paginação por cursor)

Exemplo — campanhas por dia:
```bash
curl -sS -G "https://api.ads.openai.com/v1/ad_account/insights" \
  -H "Authorization: Bearer $OPENAI_ADS_API_KEY" \
  --data-urlencode 'time_granularity=daily' \
  --data-urlencode 'aggregation_level=campaign' \
  --data-urlencode 'fields[]=metadata.readable_time' \
  --data-urlencode 'fields[]=campaign.id' --data-urlencode 'fields[]=campaign.name' \
  --data-urlencode 'fields[]=campaign.clicks' --data-urlencode 'fields[]=campaign.impressions' --data-urlencode 'fields[]=campaign.spend' \
  --data-urlencode 'time_ranges[]={"type":"unix_range","start":1777075200,"end":1777248000}'
```

Métricas base: `impressions`, `clicks`, `spend`, `ctr`, `cpc`, `cpm`.

## 12. Bulk API (limited preview, habilitado por conta)

`POST /bulk_mutation_jobs` — cria/atualiza até 1000 campaigns/ad_groups/ads assíncrono num job só. Se retornar `404`, a conta ainda não tem acesso.

```json
{
  "validate_only": false,
  "partial_failure": true,
  "operations": [
    {"operation_id": "create-campaign", "type": "campaign.create", "idempotency_key": "campaign-spring", "input": {"name": "...", "max_budget_micros": 100000000, "billing_event_type": "impression", "budget_type": "lifetime", "status": "paused"}},
    {"operation_id": "create-ad-group", "type": "ad_group.create", "idempotency_key": "adgrp-prospecting", "input": {"campaign_idempotency_key": "campaign-spring", "name": "...", "context_hints": ["..."], "status": "paused"}},
    {"operation_id": "create-ad", "type": "ad.create", "idempotency_key": "ad-1", "input": {"campaign_idempotency_key": "campaign-spring", "ad_group_idempotency_key": "adgrp-prospecting", "title": "...", "body": "...", "target_url": "...", "source_image_url": "...", "status": "paused"}}
  ]
}
```

Operações suportadas: `campaign.create/update`, `ad_group.create/update`, `ad.create/update`. Retorna `202` com `job_id`; poll `GET /bulk_mutation_jobs/{id}` até status terminal (`completed|partially_failed|failed`); detalhes por operação em `GET /bulk_mutation_jobs/{id}/operations`. Header `Idempotency-Key` pra retry seguro.

Limites: 1000 operações/job, 16 MiB/request, 512 KiB/operação, **10 criações a cada 10s por conta**, 5000 campanhas/ad groups não-arquivados, 5000 ads ativos/pausados por conta.

## 13. Rate limits (API pública, fora do Bulk)

| Escopo | Limite |
|---|---|
| Por endpoint | 600 req/min |
| Total por conta | 1200 req/min |

## 14. Checklist prático pra subir um anúncio de teste

1. `GET /ad_account` — confirmar conta certa e `review.status: approved`
2. `POST /upload` com a imagem do criativo → `file_id`
3. `POST /campaigns` com `status: "paused"`, budget mínimo `1000000` micros, `bidding_type` (default `impressions`)
4. `POST /ad_groups` com `billing_event_type` compatível (impression pra CPM, click pra CPC/oCPC) e `context_hints` descrevendo o público
5. `POST /ads` com `creative.type: "chat_card"`, título ≤50 chars, body ≤100 chars, `target_url`, `file_id`
6. Conferir `review_status` do ad (pode levar minutos pra `approved`)
7. Ativar: `POST /campaigns/{id}/activate` (ad group e ad já podem nascer `active`, ou ativar em cascata)
8. Acompanhar com `GET /ads/{ad_id}/insights`

## Changelog (do doc oficial)

- **16 jul 2026:** suporte a `events[].user.obref` (referência do browser do Pixel) na Conversions API.
- **16 jun 2026:** bidding oCPC (`bidding_type: "conversions"`) com 1 evento padrão.
- **11 jun 2026:** insights segmentados por produto/país/dispositivo + zero-impression product expansion.
- **3 jun 2026:** location targeting (`/geo_lookup/search`, `targeting.locations.include`) + endpoints de conversion setup/reporting.
- **v1:** versão inicial publicada.
