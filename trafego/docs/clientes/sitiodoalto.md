# Sítio do Alto

Conta Google Ads: 482-451-6233.

**Estado na última checagem:** campanha [PESQUISA][SITIODOALTO] ativa, ~5 conversões/7 dias (Enviar formulário de lead) — rastreamento OK.

A conversão "Clique WhatsApp" apareceu "Inativo"/0 dados em algum momento — investigado e **não era bug**: o widget flutuante é form de lead (não deveria disparar essa conversão mesmo); o botão certo é "Reservar" no header (componente `Navbar.tsx`), que disparou corretamente quando testado ao vivo. Conclusão: rastreamento OK, só não havia clique real nesse botão específico ainda. Ver `docs/GOTCHAS-TECNICOS.md` — status "Inativo" sozinho nunca é diagnóstico suficiente, sempre testar o clique de verdade antes de reportar bug.
