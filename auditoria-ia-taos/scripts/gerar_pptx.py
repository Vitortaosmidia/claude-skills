#!/usr/bin/env python3
"""Gera a apresentacao.pptx da Auditoria de IA a partir de um JSON estruturado.

Uso:
    python3 gerar_pptx.py <slides.json> <saida.pptx>

Formato esperado do slides.json:
{
  "cliente": "Nome da Empresa",
  "area": "Vendas",
  "data": "2026-08-14",
  "resumo_executivo": "texto corrido...",
  "contexto": "texto corrido...",
  "diagnostico": "texto corrido...",
  "backlog": [
    {"nome": "Prospeccao LinkedIn", "impacto": 5, "esforco": 2,
     "quadrante": "Quick win", "ganho_estimado": "~20h/mes"},
    ...
  ],
  "iniciativas": [
    {"titulo": "Automacao do posse-reuniao", "problema": "...",
     "solucao": "...", "plano": "...", "metricas": "..."},
    ...
  ],
  "roadmap": [
    {"fase": "Fase 1 (mes 1-2)", "itens": ["Item 1", "Item 2"]},
    ...
  ]
}

Todas as chaves de texto sao opcionais exceto "cliente" e "area" -- secoes
ausentes ou vazias simplesmente nao geram slide. "backlog", "iniciativas" e
"roadmap" sao listas; se vazias ou ausentes, a secao correspondente e pulada.
"""

import json
import sys
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
except ImportError:
    sys.exit(
        "Faltou o pacote python-pptx. Instale com:\n"
        "  pip3 install --user python-pptx\n"
        "e rode o script de novo."
    )

TITLE_LAYOUT = 0
SECTION_LAYOUT = 1  # titulo + corpo (bullet layout padrao do template default)
BLANK_LAYOUT = 6


def load_data(json_path: str) -> dict:
    path = Path(json_path)
    if not path.exists():
        sys.exit(f"Arquivo nao encontrado: {json_path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"JSON invalido em {json_path}: {e}")


def add_title_slide(prs: Presentation, data: dict):
    slide = prs.slides.add_slide(prs.slide_layouts[TITLE_LAYOUT])
    slide.shapes.title.text = f"Auditoria de IA — {data.get('cliente', 'Cliente')}"
    subtitle = slide.placeholders[1]
    area = data.get("area", "")
    dataref = data.get("data", "")
    subtitle.text = " · ".join(p for p in [area, dataref] if p) or "Taos AI"


def add_text_slide(prs: Presentation, title: str, body: str):
    if not body:
        return
    slide = prs.slides.add_slide(prs.slide_layouts[SECTION_LAYOUT])
    slide.shapes.title.text = title
    tf = slide.placeholders[1].text_frame
    tf.word_wrap = True
    paragraphs = [p.strip() for p in body.split("\n") if p.strip()]
    if not paragraphs:
        return
    tf.text = paragraphs[0]
    for p in paragraphs[1:]:
        para = tf.add_paragraph()
        para.text = p


def add_backlog_slide(prs: Presentation, backlog: list):
    if not backlog:
        return
    slide = prs.slides.add_slide(prs.slide_layouts[BLANK_LAYOUT])
    left = Inches(0.5)
    top = Inches(0.4)
    title_box = slide.shapes.add_textbox(left, top, Inches(9), Inches(0.6))
    title_box.text_frame.text = "Backlog de oportunidades"
    title_box.text_frame.paragraphs[0].font.size = Pt(28)
    title_box.text_frame.paragraphs[0].font.bold = True

    rows = len(backlog) + 1
    cols = 4
    table_shape = slide.shapes.add_table(
        rows, cols, left, Inches(1.1), Inches(9), Inches(0.4 * rows)
    )
    table = table_shape.table
    headers = ["Oportunidade", "Impacto", "Esforço", "Quadrante"]
    for c, h in enumerate(headers):
        table.cell(0, c).text = h
    for r, item in enumerate(backlog, start=1):
        table.cell(r, 0).text = str(item.get("nome", ""))
        table.cell(r, 1).text = str(item.get("impacto", ""))
        table.cell(r, 2).text = str(item.get("esforco", ""))
        table.cell(r, 3).text = str(item.get("quadrante", ""))
    for row in table.rows:
        for cell in row.cells:
            for para in cell.text_frame.paragraphs:
                para.font.size = Pt(12)


def add_iniciativa_slide(prs: Presentation, iniciativa: dict, numero: int):
    titulo = iniciativa.get("titulo") or f"Iniciativa {numero}"
    slide = prs.slides.add_slide(prs.slide_layouts[SECTION_LAYOUT])
    slide.shapes.title.text = f"Prioridade {numero}: {titulo}"
    tf = slide.placeholders[1].text_frame
    tf.word_wrap = True
    campos = [
        ("Problema", iniciativa.get("problema")),
        ("Solução", iniciativa.get("solucao")),
        ("Plano de implementação", iniciativa.get("plano")),
        ("Métricas de sucesso", iniciativa.get("metricas")),
    ]
    campos = [(label, val) for label, val in campos if val]
    if not campos:
        return
    tf.text = f"{campos[0][0]}: {campos[0][1]}"
    for label, val in campos[1:]:
        para = tf.add_paragraph()
        para.text = f"{label}: {val}"


def add_roadmap_slide(prs: Presentation, roadmap: list):
    if not roadmap:
        return
    slide = prs.slides.add_slide(prs.slide_layouts[SECTION_LAYOUT])
    slide.shapes.title.text = "Roadmap"
    tf = slide.placeholders[1].text_frame
    tf.word_wrap = True
    first = True
    for fase in roadmap:
        nome_fase = fase.get("fase", "Fase")
        itens = fase.get("itens", [])
        linha = nome_fase + (": " + "; ".join(itens) if itens else "")
        if first:
            tf.text = linha
            first = False
        else:
            para = tf.add_paragraph()
            para.text = linha


def main():
    if len(sys.argv) != 3:
        sys.exit(f"Uso: python3 {sys.argv[0]} <slides.json> <saida.pptx>")

    data = load_data(sys.argv[1])
    if not data.get("cliente") or not data.get("area"):
        sys.exit("O slides.json precisa ter pelo menos 'cliente' e 'area' preenchidos.")

    prs = Presentation()
    add_title_slide(prs, data)
    add_text_slide(prs, "Resumo executivo", data.get("resumo_executivo", ""))
    add_text_slide(prs, "Contexto atual", data.get("contexto", ""))
    add_text_slide(prs, "Diagnóstico", data.get("diagnostico", ""))
    add_backlog_slide(prs, data.get("backlog", []))
    for i, iniciativa in enumerate(data.get("iniciativas", []), start=1):
        add_iniciativa_slide(prs, iniciativa, i)
    add_roadmap_slide(prs, data.get("roadmap", []))

    out_path = Path(sys.argv[2])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))
    print(f"Apresentação gerada: {out_path} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
