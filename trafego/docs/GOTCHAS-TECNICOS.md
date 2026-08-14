# Gotchas técnicos — acumulados na operação

Coisas que erraram na prática (ou quase erraram) usando as APIs e o navegador pra gerir essas contas. Ler antes de confiar cegamente num número ou automatizar uma ação nova.

## Meta Ads (Graph API)

- **Vídeo do criativo:** `object_story_spec.video_data.video_id` é o vídeo real do anúncio. O campo `video_id` na raiz do creative costuma ser **outro** vídeo — não confundir.
- **Hook rate:** use sempre `video_view` (visualização de 3s+) de dentro de `actions`. O campo `video_play_actions` conta autoplay mudo — praticamente igual às impressões, não mede gancho de verdade.
- **Conversões customizadas não aparecem no relatório padrão.** `src/report.js` só filtra os `action_type` padrão da Meta (`purchase`, `lead`, `initiate_checkout` etc.). Uma campanha que otimiza pra uma **conversão customizada** (objetivo `OUTCOME_LEADS`, `optimization_goal: OFFSITE_CONVERSIONS` com `promoted_object.custom_conversion_id`) aparece como **zero conversão** no relatório — não porque a página esteja quebrada, mas porque o script não sabe procurar aquele `action_type` específico (`offsite_conversion.custom.<id>`). **Sempre confira o objetivo real da campanha (`campaign.objective` e `adset.optimization_goal`/`promoted_object`) antes de declarar uma campanha "sem conversão".** Achado em 11/08/2026 na campanha WORKSHOP do Gabaritando — relatório automático tinha concluído "página quebrada" e estava errado; a campanha gerava ~260 leads/semana a ~R$4,50 cada via conversão customizada.
- **Upload de vídeo grande** (dezenas/centenas de MB): sempre use o protocolo resumível (`upload_phase: start → transfer (loop) → finish`) no endpoint `{account}/advideos`. Upload simples falha/trunca silenciosamente acima de ~100MB.
- **Rate limit (erro 17, `User request limit reached`):** espere alguns minutos antes de tentar de novo. Não insista em loop curto.
- **Permissão de vídeo por Página:** algumas contas (ex. BM Caderno do Aprovado — Beto/Gabaritando) retornam `Unsupported get request... missing permissions` ao buscar o vídeo de certos criativos, mesmo o token tendo `ads_management` funcionando pra tudo mais na conta. Parece ser falta de permissão de conteúdo daquela Página específica pro System User Token — provavelmente precisa um admin do Business Manager conceder acesso. Nesses casos, usar a thumbnail/imagem estática como alternativa.

## Hotmart (Payments API)

- **`/sales/history` só retorna vendas `APPROVED`/`COMPLETE`.** Confirmado em 3 contas diferentes — é limitação da própria API, não bug do nosso lado. Não dá pra ver vendas recusadas/pendentes por essa rota.
- **Renovação de assinatura conta como "venda" na API, mas o Meta nunca vê isso.** O campo é `purchase.recurrency_number` — quando `> 1`, é renovação cobrada direto no cartão, sem o cliente voltar ao site (o pixel do Meta não dispara `Purchase` de novo). **Pra comparar com o Meta, sempre filtrar `recurrency_number <= 1` (vendas novas)**, nunca o total bruto — senão o número de "vendas" fica inflado 3-4x. Erro real cometido: um relatório do Filipe contou 106-108 "vendas"/mês quando só ~23-29 eram novas.
- **Boleto parcelado (`payment.type: BILLET`, `installments_number: N`) não é assinatura, mas também não é "uma venda = valor total".** `purchase.is_subscription` vem `false` e `recurrency_number: 1` mesmo assim — só que `price.value` é o valor de **uma parcela**, não o valor total do plano. As parcelas seguintes aparecem como transações separadas nos meses seguintes, cada uma com seu próprio `recurrency_number` incremental. Pra receita real do contrato, é preciso somar `price.value × installments_number` (ou simplesmente saber que aquele valor baixo isolado — ex. R$90 numa mentoria de R$900 — é só a primeira parcela, não o preço real do produto). Achado em 11/08/2026, Gabaritando.
- **`purchase.tracking.source_sck`** às vezes já vem com o nome da campanha do Meta embutido (ex.: `instagram|bio|gcm-ipatinga|com-video`). Quando presente, é a forma mais confiável de cruzar venda real com campanha específica — mais confiável que tentar bater UTM manualmente. Nem toda venda tem esse campo preenchido (depende do site ter capturado UTM certo — ver seção de bugs de site abaixo).

## Kiwify

- **`/v1/sales` retorna TODOS os status** (paid, refused, waiting_payment, refunded) — diferente da Hotmart. Mas **não tem nenhum campo de UTM/tracking por venda**, então não dá pra cruzar venda individual com campanha específica, só bater volume/receita total do dia.
- Precisa do header extra `x-kiwify-account-id` além do token OAuth2 — só client_id/secret não é suficiente.

## Greenn

- Sem documentação pública de API REST indexada — só documentação de webhook (push), que não serve pra puxar histórico de vendas (pull). O base URL `api.greenn.com.br` não existe. A doc real de API fica atrás de login no painel do próprio cliente (Aplicativos → Integrações → Webhook → "Ver documentação") — precisa pegar isso direto com quem tem acesso ao painel antes de implementar `src/greenn.js` de verdade.

## Bugs de UTM já encontrados em sites de cliente

Em pelo menos dois sites de cliente, o problema real por trás de "poucas vendas atribuídas" não era o Meta nem a Hotmart — era o **próprio site perdendo o UTM antes do clique em comprar**:

- **Site multi-rota que só lê UTM da URL atual:** se o usuário navega internamente antes de clicar em "Comprar" (ex. `/` → `/anual`), o UTM se perde mesmo estando salvo em `sessionStorage` — o bug estava em o botão de checkout ler `window.location.search` direto em vez do valor já capturado e salvo. Corrigido usando sempre o valor persistido (`getStoredUtms()`), nunca a URL da página atual isolada.
- **Site sem NENHUM mecanismo de UTM:** o link de checkout era um `<a href="pay.hotmart.com/...">` hardcoded no JSX, sem cookie, sem sessionStorage, sem script de rastreio no `index.html`. Isso silenciosamente derruba a porcentagem de vendas com `tracking.source` preenchido (uma conta caiu pra só ~27%). **Sempre que uma taxa de atribuição parecer baixa de mais, checar o código-fonte do site antes de suspeitar da plataforma de anúncio.**

Ver `docs/METODOLOGIA.md` pra como isso se encaixa no fluxo de diagnóstico geral.

## YouTube Ads (2026)

**Video Action Campaign não existe mais** — sem criação nova desde mar/2025, migração automática pra **Demand Gen** concluída em 2026. Uma campanha de "Vídeo" hoje (objetivo "Alcance, visualizações e engajamentos") **não otimiza conversão**; Demand Gen é a única campanha de performance no YouTube.

- **Channel controls** (desde mar/2025) separam In-stream / In-feed / Shorts no nível do **grupo de anúncios** — não colapsar canais num grupo só.
- Vídeo com menos de 10s **não é elegível pra In-stream** (a superfície que mais vende). Mínimo 5s, acima de 15s maximiza elegibilidade.
- Começar em **Maximizar conversões**; tCPA só depois de ~50 conversões — usar tCPA no dia 1 trava a exploração.
- **Nunca editar grupo em produção pra testar criativo** — zera o aprendizado. Criativo novo = grupo novo.
- Google recomenda orçamento diário de 15× o CPA alvo — inviável pra cliente pequeno; nesse caso, concentrar tudo numa campanha só e assumir aprendizado mais lento.

## Automação de navegador — Google Ads

A UI do Google Ads usa web components (shadow DOM) e é sensível a escala de tela — cliques por coordenada erram fácil se você pular esses passos:

1. **Redimensionar a janela do Chrome pra 1440×900 antes de começar.** Sem isso, o screenshot sai numa escala diferente da viewport real e cliques por coordenada caem ~29px fora do lugar (abre o dropdown da linha de cima, por exemplo).
2. **Ler tabelas via JS percorrendo o shadow DOM, não por screenshot.** `get_page_text` não enxerga quase nada nessas páginas. Linhas = `.particle-table-row`, células = `ess-cell`:
   ```js
   function dq(sel, root = document, out = []) {
     root.querySelectorAll(sel).forEach(e => out.push(e));
     const w = (r) => r.querySelectorAll('*').forEach(el => {
       if (el.shadowRoot) { el.shadowRoot.querySelectorAll(sel).forEach(e => out.push(e)); w(el.shadowRoot); }
     });
     w(root); return out;
   }
   function ct(el){ let t=''; const w=(n)=>{ if(n.nodeType===3){t+=n.nodeValue;return;} if(n.shadowRoot)w(n.shadowRoot); n.childNodes&&n.childNodes.forEach(w); }; w(el); return t.replace(/\s+/g,' ').trim(); }
   dq('.particle-table-row').map(r => dq('ess-cell', r).map(ct).filter(x => x !== ''));
   ```
   A grid é virtualizada — só o que está renderizado sai. Aumente "Mostrar linhas" pra 100 antes de extrair.
3. **Preencher formulários via JS com eventos nativos, nunca digitação em batch.** Ao digitar, o campo cresce (label flutuante, contador) e empurra os campos de baixo — as coordenadas calculadas antes deixam de valer no meio do batch, e o texto cai no campo errado.
   ```js
   const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set; // textarea: HTMLTextAreaElement
   el.focus(); setter.call(el, valor);
   el.dispatchEvent(new Event('input', {bubbles: true}));
   el.dispatchEvent(new Event('change', {bubbles: true}));
   el.blur();
   ```
4. **"Confirme sua identidade" ao salvar** é uma barreira de autenticação (senha/2FA), não um problema de automação — não insista tentando resolver sozinho. Salve o conteúdo do formulário num arquivo antes de qualquer coisa (proteção contra perder o trabalho), peça pro dono da conta completar a verificação na aba já aberta, e só então confira que os campos sobreviveram antes de salvar.
