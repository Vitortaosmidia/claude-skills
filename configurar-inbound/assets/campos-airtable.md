# Campos da tabela "Leads" (Airtable)

Ao criar a base, crie a tabela **"Leads"** com estes 44 campos, **nesta ordem**. O primeiro é
o campo principal. O tipo de cada um está ao lado.

```
1  id_lead                 singleLineText   (campo principal)
2  agendado_em             dateTime *
3  data_hora_reuniao       dateTime *
4  nome_completo           singleLineText
5  email                   email
6  telefone                phoneNumber
7  empresa_informada       singleLineText
8  cargo_informado         singleLineText
9  url_linkedin            url
10 status_linkedin         singleSelect  [encontrado_auto, precisa_revisao, nao_encontrado]
11 primeiro_nome           singleLineText
12 sobrenome               singleLineText
13 titulo_perfil           singleLineText
14 cargo_atual             singleLineText
15 empresa_atual           singleLineText
16 url_linkedin_empresa    url
17 localizacao             singleLineText
18 cidade                  singleLineText
19 pais                    singleLineText
20 sobre                   multilineText
21 principais_habilidades  multilineText
22 conexoes                number  (precisão 0)
23 seguidores              number  (precisão 0)
24 email_encontrado        email
25 url_foto_perfil         url
26 nome_empresa            singleLineText
27 site_empresa            url
28 setor_empresa           singleLineText
29 tamanho_empresa         singleLineText
30 ano_fundacao            number  (precisão 0)
31 sede_empresa            singleLineText
32 especialidades_empresa  multilineText
33 tipo_empresa            singleLineText
34 slogan_empresa          singleLineText
35 descricao_empresa       multilineText
36 seguidores_empresa      number  (precisão 0)
37 telefone_empresa        phoneNumber
38 etapa_negociacao        singleSelect  [novo, enriquecido, mensagem_criada, enviado, precisa_revisao]
39 mensagem_personalizada  multilineText
40 status_envio            singleSelect  [pendente, enviado, falhou]
41 enviado_em              dateTime *
42 observacoes             multilineText
43 json_bruto_pessoa       multilineText
44 json_bruto_empresa      multilineText
```

**\* Campos dateTime** — use: formato de data `iso`, formato de hora `24hour`, fuso
`America/Sao_Paulo`.
**Campos singleSelect** — crie as opções exatamente com os nomes entre colchetes.
