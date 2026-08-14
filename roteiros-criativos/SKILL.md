---
name: roteiros-criativos
description: Cria roteiros de criativo (vídeo e estático) para anúncio de infoproduto, partindo dos criativos que JÁ venderam em outras contas. Minera os campeões na Meta API, transcreve os vídeos vencedores, extrai os padrões de gancho que funcionaram e adapta pro produto novo com fato real, nunca inventado. Use quando o usuário pedir: roteiro de criativo, roteiro de anúncio, criar criativos pra cliente novo, adaptar criativo campeão, "o que funcionou em outra conta", banco de criativos vencedores, transcrever criativos, ou biblioteca de ganchos.
---

# Roteiros de Criativo — a partir do que já vendeu

Roteiro bom não nasce de brainstorm. Nasce de **criativo que já vendeu**, destrinchado até o gancho, e reaplicado num produto novo com os fatos reais dele.

O fluxo tem 4 blocos: **minerar → transcrever → destilar padrão → escrever com fato real.** Nunca pule o último.

> Esta skill escreve roteiro. Pra analisar conta, escalar, pausar ou montar campanha, use a skill `trafego`.

---

## 1. Minerar os campeões (Meta API)

Fonte de padrão = anúncio com **ROAS bom E volume**, não com ROAS alto e sorte.

**Sempre curl + token do `.env`**, não os MCP tools de ads. Token em `~/.claude/skills/trafego/.env` (`META_ACCESS_TOKEN`).

```bash
cd ~/.claude/skills/trafego && set -a && source .env && set +a
ACC=<account_id_sem_act_>
URL="https://graph.facebook.com/v21.0/act_${ACC}/insights"
PARAMS="level=ad&fields=ad_id,ad_name,campaign_name,adset_name,spend,clicks,impressions,ctr,cpm,actions,action_values&date_preset=last_90d&limit=200&access_token=${META_ACCESS_TOKEN}"
# paginar com jq: .paging.next até acabar, acumular .data[] num .jsonl
```

Achar o `account_id` do cliente: `me/adaccounts?fields=name,account_id,account_status&limit=200`.

**Regras de leitura** (as mesmas do `trafego`, resumidas):

- **Filtro de volume ANTES de ranquear:** `gasto ≥ R$300 OU compras ≥ 3`. Sem isso, R$23 gastos + 1 venda de sorte vira "campeão" com ROAS 22.
- **Agregue por `ad_name`**, não por `ad_id`. O mesmo criativo roda em várias campanhas/conjuntos e aparece fatiado.
- Compra = `omni_purchase` em `actions`; receita = `omni_purchase` em `action_values`.
- **ROAS-gerenciador infla.** Serve pra ranquear padrão criativo, não pra prometer resultado.
- **90 dias > 14 dias** pra garimpo de padrão. Em 14d sobram poucos anúncios com volume.

Saída deste bloco: tabela `anúncio · gasto · compras · receita · ROAS · CPA · CTR`, ordenada, e o campeão real apontado (maior volume com ROAS sólido, não o maior ROAS).

## 2. Achar e separar os arquivos no Drive

Os criativos vivem no Drive da agência, em pasta por cliente. Padrão comum:
`TM - <Cliente> / Criativos / <NNN nicho> / VIDEO|ESTATICO`, ou `<Ano>/<Mês>/<Produto>/Semana N`.

- Busque por `title contains 'CV80'` etc. e **confirme o dono/pasta** com `get_file_metadata` antes de assumir que é do cliente certo. Códigos tipo `CV31` se repetem entre clientes diferentes.
- Duplique pra uma pasta de trabalho (`copy_file` com `parentId` + `title` já limpo, num passo só).
- Se um campeão não aparecer em lugar nenhum da árvore do cliente, **diga que não achou**, não substitua por um parecido.

**Limitação do MCP do Drive:** só tem `create` / `copy` / `read`. **Não tem editar, renomear nem apagar.** Consequências práticas:
- Nomear certo já no `copy_file`, senão fica "Cópia de..." pra sempre.
- Pra "editar" um Doc: recriar e pedir pro usuário apagar o antigo.
- Ao recriar versão, **use título diferente** (`v1 - ...`, `v2 - ...`). Dois docs com nome idêntico na mesma pasta viram confusão garantida.
- Leitura de pasta de outra conta (ex.: `taosmidia@gmail.com`) funciona se compartilhada; só **criar** arquivo na conta da empresa é que exige n8n.

## 3. Transcrever os vídeos

Sem transcrição você só tem o nome do arquivo. O gancho está no áudio.

**Setup** (uma vez): `pip3 install --user mlx-whisper` — Apple Silicon, roda local. `ffmpeg` já costuma estar instalado. Binário fica em `~/Library/Python/3.12/bin`, adicione ao PATH.

```bash
# 1. áudio
ffmpeg -y -i "video.mp4" -vn -acodec pcm_s16le -ar 16000 -ac 1 "audio_tmp/video.wav" -loglevel error

# 2. transcrição (loop em python, modelo carrega 1x)
python3 -c "
import mlx_whisper
r = mlx_whisper.transcribe('audio_tmp/video.wav',
    path_or_hf_repo='mlx-community/whisper-medium-mlx', language='pt')
print(r['text'])"
```

- Rode o lote em **background**; ~1 a 5 min por vídeo, os grandes demoram.
- O stdout do lote fica em buffer. **Acompanhe contando arquivos** na pasta de saída, não pelo log.
- Whisper pega **só o que é falado**. Texto em overlay/legenda embutida fica de fora.
- Estático (CE/CC) não precisa disso: `read_file_content` no PNG/JPG faz OCR e devolve o texto da peça.

## 4. Destilar o padrão

Leia todas as transcrições juntas e nomeie o **mecanismo** de cada uma, não o assunto. Assunto não transfere entre nichos; mecanismo transfere.

**Biblioteca de padrões já validada** (extraída de campeões reais de contas de concurso público, 90d, ROAS + volume):

| Padrão | Como abre | Por que funciona |
|---|---|---|
| **Benefício direto** | "Já imaginou ganhar 10 mil reais mais benefícios?" | Vende o resultado, não o produto |
| **Barreira mínima** | "Sabe o que você precisa ter? Vontade de mudar de vida. É só isso." | Mata a objeção de pré-requisito |
| **Prova social nominal** | "Sabe o que a Tati, a Laís e o Eduardo têm em comum?" | Espelhamento: "se eles fizeram, eu faço" |
| **Fracasso → virada** | "Eu precisei ser reprovada em dois concursos pra aprender..." | Vulnerabilidade compra confiança e prepara o mecanismo |
| **Origem / dor específica** | "Trabalhei 3 anos escala 6x1 por salário mínimo..." | Dor concreta com número real |
| **Indicação de terceiro** | "O Beto, aprovado em 1º lugar, liberou o material dele..." | Valida sem soar autopromoção |
| **Urgência por timing** | "Cada dia que você deixa de estudar é um passo atrás" | Pressão sem desconto nem prazo artificial |
| **Pergunta / objeção lógica** | "Por que tanta gente que sabe a matéria trava na hora de escrever?" | Questiona a necessidade, joga o lead na página atrás da resposta |
| **Insights numerados** | "Três coisas que eu vejo errado toda vez que corrijo..." | Entrega valor antes de pedir |

Tom que se repete nos vencedores: **1ª pessoa, informal (né, tá, pra, cara), sem hype**, mecanismo explicado antes do CTA, fecho sempre em "toque em Saiba Mais".

Categorias do direcionamento criativo da casa: **Chamada Direta · Pergunta · Remarketing (quebra de objeção) · Reels de oferta · Reels de remarketing**. Marque cada roteiro com a sua.

## 5. Levantar o fato real do produto novo

**Antes de escrever, leia o material do cliente, não só a página pública.** A página resumida engana: na pasta do cliente costuma existir copy já validada com ele, roteiro de aula, edital, prints de depoimento. É de lá que sai o gancho forte.

Monte uma lista de fatos com origem verificada: oferta, preço, prazo real, entregáveis, mecanismo, garantia, depoimentos (com nome, número e **de qual prova** vieram), regras do edital.

**Onde nasce o erro** (todos aconteceram de verdade):
- Assumir o mecanismo. "Você escreve em PDF" quando na real o aluno **escreve à mão e fotografa** — quem devolve PDF+áudio é o professor.
- Fechar lista que o cliente já corrigiu. "11 gêneros" quando o edital diz "entre outras possibilidades", rol **aberto** — e a lista aberta era argumento de venda melhor.
- Confundir datas próximas. Correção vale até 20/09, mas **último envio com garantia de devolução é 16/09**.
- Colar resultado de outra prova no produto novo. Nota de aluno é de um concurso **anterior**, não da prova que ainda vai acontecer.
- Usar depoimento nominal com **autorização de imagem pendente**.

Os melhores ganchos costumam estar no que **zera / desclassifica / elimina** o candidato, e quase ninguém leu. Procure isso no edital ou nas regras do produto.

## 6. Escrever

Um roteiro por padrão. Texto corrido, 1ª pessoa, pronto pra teleprompter, 30 a 60s de fala.

**Regras de escrita (inegociáveis):**
- **Sem travessão (—)** em nenhum contexto. Vírgula, ponto, hífen simples, ou reescreve.
- **Sem "não é sobre X, é sobre Y"** e variações. Lê como texto de IA. Escreve direto: "O que decide não é dom, é estrutura."
- Sem emoji, sem hype ("revolucionário", "segredo que ninguém conta").
- Contração natural do falado: tá, pra, né.
- Mecanismo antes do CTA. CTA único e específico.
- Se o cliente tem bordão de abertura/fechamento próprio, use o dele, literal.

**Auditoria antes de entregar.** Releia cada roteiro e classifique cada afirmação:
1. Fato verificado no material → ok.
2. Elaboração em cima de fato real → ok, mas sinalize.
3. Número, citação ou depoimento **inventado** → tira ou marca `[ilustrativo, não é citação real]`.

Se o usuário perguntar "você não inventou nada?", responda com a auditoria item por item, incluindo o que você embelezou. Não diga que está tudo verificado se não está.

## 7. Entregar

Google Doc na pasta do cliente. **Só o roteiro**: título + roteiros numerados com o nome do padrão. Sem cabeçalho de metodologia, sem lista de fatos-base, sem observação final, sem código de referência do criativo original (`CV05-CVE` etc.). Isso é nota interna, não vai no entregável.

Pendência que trava publicação (autorização de imagem, dado a confirmar) **não vai no doc**: fala na conversa.

Se pedirem versão visual, use o design system do cliente/agência via `DesignSync` (`list_projects` → `get_file` nos tokens) e monte HTML com os tokens reais. **Só publique artifact se pedirem.**

## Comandos frequentes

- "puxa os criativos campeões dos últimos 90 dias da conta X"
- "acha esses criativos no Drive e separa numa pasta"
- "transcreve os vídeos campeões"
- "quais padrões de gancho aparecem nos vencedores?"
- "cria 5 roteiros pro cliente novo usando esses padrões"
- "qual desses roteiros é criativo de pergunta / de remarketing?"
- "você não inventou nada? confere com o material do cliente"
- "salva os roteiros num doc na pasta do cliente"
