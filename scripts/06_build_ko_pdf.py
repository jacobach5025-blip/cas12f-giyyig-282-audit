#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:45 KST
"""06_build_ko_pdf.py — Claude Conjecture #282 (Cas12f–GIY-YIG fusion) 독립 감사논문
국문 PDF 빌더 (ReportLab). 결과는 publish/cas12f-giyyig-282-audit/MANUSCRIPT_KO.pdf.

입력: figures/fig1–fig4 (*.png), results/*.json (수치는 본 스크립트에 고정 기재; 재계산은
scripts/01–05로 검증). 폰트: reports/assets/fonts/Noto*KR*.ttf.
"""
import os
import shutil

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("CAS282_UPDATE_TS") or "2026-12-28 11:45 KST"
VERSION = "v1.0.0"
DATADATE = "2026-12-28"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))  # workspace root
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
PKG_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")
OUT_PDF = os.path.join(ROOT, "reports", "2026-282-Cas12f-GIY-YIG-감사논문.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
PANEL_WARM = HexColor("#FAF8F3")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["small"] = ParagraphStyle("small", fontName="NotoSansKR", fontSize=7.2, leading=10.7,
                            textColor=SLATE, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["h3"] = ParagraphStyle("h3", fontName="NotoSansKR-Bold", fontSize=9.45, leading=12.8,
                         textColor=NAVY_SOFT, wordWrap="CJK", spaceBefore=4.0, spaceAfter=1.6, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellc"] = ParagraphStyle("cellc", parent=S["cell"], alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=TA_RIGHT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)
S["kpi_l"] = ParagraphStyle("kpi_l", fontName="NotoSansKR", fontSize=6.5, leading=9.0,
                            textColor=MUTED, alignment=TA_LEFT)
S["kpi_v"] = ParagraphStyle("kpi_v", fontName="NotoSansKR-Bold", fontSize=9.6, leading=12.6,
                            textColor=NAVY, alignment=TA_LEFT)
S["callout_t"] = ParagraphStyle("callout_t", fontName="NotoSansKR-Bold", fontSize=7.9, leading=10.8,
                                textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.5)
S["callout_b"] = ParagraphStyle("callout_b", fontName="NotoSansKR", fontSize=7.35, leading=11.1,
                                textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK")


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def h3(text):
    return Paragraph(text, S["h3"])


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption} · 파일: <code>figures/{fname}</code>', S["figcap"]),
    ])


def callout(title, text, accent=GOLD, bg=HexColor("#F4F7FA")):
    inner = [[Paragraph(esc(title), S["callout_t"])], [Paragraph(text, S["callout_b"])]]
    t = Table(inner, colWidths=[CONTENT_W - 14], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ]))
    return KeepTogether([Spacer(1, 2), t, Spacer(1, 7)])


def kpi_strip(items):
    cells = []
    for label, value in items:
        cells.append([Paragraph(esc(label), S["kpi_l"]), Paragraph(value, S["kpi_v"])])
    inner = [[c[0] for c in cells], [c[1] for c in cells]]
    n = len(items)
    t = Table(inner, colWidths=[CONTENT_W / n] * n, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL),
        ("LINEABOVE", (0, 0), (-1, 0), 1.4, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.4, RULE),
        ("LINEAFTER", (0, 0), (-2, -1), 0.4, RULE_LIGHT),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return KeepTogether([t, Spacer(1, 8)])



TITLE_KO = "Claude Conjecture #282 독립 감사 — Cas12f형 융합 단백질의 퇴화 RuvC · GIY-YIG 도메인"
SUBTITLE_KO = "Table S1 대표 융합 526 aa · PF10544 372–462 · AF3 3작업 15모델 (가이드 템플릿 ON / 템플릿-프리 / 셔플 가이드)"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 9)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.2)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.8)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST)  |  버전 {VERSION}")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.9)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #282  ·  Cas12f–GIY-YIG FUSION  ·  AF3 3 JOBS / 15 MODELS  ·  TEMPLATE-FREE CONTROL")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.8)
    c.drawString(LM + 2, H - 190, "Claude Conjecture #282")
    c.setFont("NotoSerifKR-Black", 20.4)
    c.drawString(LM + 2, H - 228, "독립 컴퓨테이션 감사 — 퇴화 RuvC와")
    c.drawString(LM + 2, H - 262, "융합 GIY-YIG 도메인을 가진 Cas12f형 phage 단백질")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, H - 286,
                 "대표 융합 526 aa · 8J12 sgRNA 대리 224 nt · TTN(TTA) dsDNA 35 bp · seeds 282001 / 282004 / 282002")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, H - 303,
                 "— “가이드 10/10 모델 ipTM 0.64–0.68·PAE 1.9–3.2 Å vs 셔플 5/5 0.14·PAE 20–26 Å — 템플릿-프리에서도 유지”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM + 4, H - 320,
                 "AF3 체인: A=단백질(526 aa) · B=DNA NTS(35 nt) · C=DNA TS(35 nt) · D=sgRNA(224 nt) (15/15 검증) · PF10544 372–462 · R395/E423 · D225→S233")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 338, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 360, "핵심 수치 — Phase 1 재검증 + Phase 2 AF3 15모델", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 118
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("ipTM 0.64–0.68 vs 0.14", "0.64–0.68", "가이드 10/10 vs 셔플 0.14 (5/5)\nON 0.67–0.68 · noTpl 0.64–0.67", GREEN),
        ("PAE A→D 최소거리", "1.87–2.83 Å", "셔플 20.76–24.38 Å\nA→B 2.0–3.0 vs 20–26 · A→C 2.3–3.2 vs 20–26 Å", GOLD_DARK),
        ("GIY-YIG Cα pLDDT", "71.1–73.1", "PF10544 372–462 · noTpl 72.03–73.08\nAF3 템플릿 4개 — GIY-YIG 없음", TERRA),
        ("R395/E423 주의", "2.12–4.72 Å", "셔플도 스침 · 가이드 4.59–7.97 Å\n거리 지표 단독 금지 — 신호는 ipTM/PAE", NAVY),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.5)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 16.5 if len(val) < 11 else 13.5)
        c.drawString(cx + 6, py + ph - 50, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 5.2)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 68 - k * 9, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 578, 2.2, 42, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.7)
    c.drawString(LM + 18, H - 550,
                 "“가이드 10/10 모델 ipTM 0.64–0.68·PAE 1.9–3.2 Å vs 셔플 5/5 0.14·PAE 20–26 Å으로 완전 분리 —")
    c.drawString(LM + 18, H - 565, "템플릿을 모두 제거해도 거의 그대로. 그러나 셔플 DNA도 R395/E423에 2.1–4.7 Å로 스치고, PAM 극성은 8J12와 반대다.”  — Ⅲ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.6)
    c.drawString(LM + 18, H - 580, "본 논문 Ⅲ장 결과 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 668, W - 2 * LM - 8, 54
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("RuvC 퇴화", "D225→S233 · E324/D401 gap", "Zn finger 소실 · PF07282 무신호", GREEN),
        ("GIY-YIG", "PF10544 372–462 · 16.9", "R152→R395 · E177→E423", GOLD_DARK),
        ("AF3 가이드 조립", "ipTM 0.64–0.68 vs 0.14", "10/10 vs 5/5 · 템플릿-프리 동일", TERRA),
        ("절단 활성", "미검증", "AF3 ≠ 촉매 증명 · 대리 sgRNA", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 7.2)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.6)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.6)
        c.drawString(cx + 8, vy + 9, verdict)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-27 / 28 (KST)", LM + 4),
        ("작성일", "2026-12-28", LM + 130),
        ("업데이트", UPDATE_TS, LM + 204),
        ("버전", VERSION, LM + 390),
        ("작성", "길보다 (@gilboda1), Ph.D.", LM + 436),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 7.0 if lab != "작성" else 6.4)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지(Preprint, 미투고 · DOI pending) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 작성: 길보다(@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 6.1)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스 범위) · local build pending release")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_af3_15models.py로 원시 AF3 출력에서 재계산 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © 길보다")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM, H - 46, "Claude Conjecture #282 독립 감사 — Cas12f형 융합 단백질의 퇴화 RuvC · GIY-YIG · AF3 3작업 15모델")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지(미투고 · DOI pending)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="길보다 (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #282 독립 감사 — Cas12f–GIY-YIG 융합, PF10544 372–462, AF3 3작업 15모델(템플릿-프리 대조)",
                                 keywords="Claude Conjecture 282; Cas12f; Cas12f1; GIY-YIG; T5orf172; PF10544; degenerate RuvC; AlphaFold 3; AlphaFold Server; template-free control",
                                 creator="길보다 (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract + doc info =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #282(버전 2, 2026-12-17; <code>conjectures.claude.com/genome-gazing/282</code>; "
        "<code>content_sha256 7f74eb36…3efe</code>; status conjecture/Open)는 «Cas12f형 phage 단백질 중 퇴화한 RuvC 핵산분해효소 도메인을 가진 것들이 융합된 GIY-YIG 도메인으로 DNA를 자를 수 있다»고 묻는다[1]. "
        "원문은 33개 전장 융합 단백질(68 loci, 50 groups), 첫 RuvC 촉매 Asp 소실(RuvC-I 22/25 vs 0/33), zinc finger 소실(74/77 vs 0/33), C-말단 GIY-YIG/T5orf172(PF10544; 활성부위 6잔기 33/33, 평균 39 % 동일도), I-TevI 1LN0에 대한 TM 0.50, guide RNA scaffold(146-column CM, 55/68), TTN PAM(13/14)을 보고한다. "
        "이 감사는 공개 기록과 AlphaFold 3(AF3, AlphaFold Server)로 검증 가능한 부분만 다룬다.", "abstract"))
    st.append(P(
        "<b>방법.</b> <i>Phase 1(공개 기록 재검증, 2026-12-27):</i> Altae-Tran 등 2023 Science Table S1(127,994 대표서열)에서 대표 융합 특정, Pfam HMM(PF10544·PF01541·PF07282), AsCas12f1(A0A2U3D0N8)과 homolog A0A6N7XIU3에 대한 BLOSUM45 local 정렬, AlphaFold DB v6 템플릿 기록, 8J12 참조 서열, 범위를 정한 선행 감사 검색. "
        "<i>Phase 2(AF3, 2026-12-28):</i> <b>3작업 × 5모델 = 15모델</b>(작업당 seed 1개): (i) <code>guide</code> — 융합 526 aa + PDB 8J12 AsCas12f1 sgRNA 대리 224 nt + 5′-TTA(TTN) 설계 35-bp dsDNA, <code>useStructureTemplate: true</code>, seed <b>282001</b>; "
        "(ii) <code>notpl</code> — 동일 서열, <code>useStructureTemplate: false</code>, seed <b>282004</b> (템플릿-프리 대조; <code>templates/</code> 없음, mmCIF 5개 모두 <code>_ma_template</code> 0줄); "
        "(iii) <code>scr</code> — 역순(20 nt) 셔플 스페이서 guide, 같은 골격, 템플릿 ON, seed <b>282002</b>. 모든 지표는 원시 AF3 출력에서 재계산했다. "
        "<b>체인 귀속은 출력 mmCIF 서열과 토큰 수로 15/15 검증: A = 단백질(526 aa), B = DNA 35 nt(입력 «NTS»), C = DNA 35 nt(입력 «TS»), D = sgRNA(224 nt)</b> — 입력 JSON 순서(단백질, RNA, DNA, DNA)와 다르다.", "abstract"))
    st.append(P(
        "<b>결과.</b> (1) <b>Phase 1.</b> Table S1의 127,994개 대표서열 중 430 aa 이상이면서 R395·E423을 가진 행은 <b>47개</b>이고, 이 중 PF10544 HMM 양성은 <b>단 하나</b> — <code>IMG_3300015360&amp;&amp;0163144_10299037&amp;&amp;10_1591_-1</code>(526 aa; AsCas12f1 정렬 점수 218, 85/306 동일 27.8 %; homolog 정렬 106, 50/156 동일 32.1 %, 융합의 29.7 % 커버)다. "
        "촉매 삼중주는 D225→<b>S233</b>(비산성), E324·D401→<b>정렬 공백</b>; zinc finger C372/C375/C391/C394 중 <b>C372→C368</b> 하나만 유지; PF10544는 C-말단 <b>372–462(91 aa)</b>에 히트(도메인 점수 16.9, i-E 3.9×10<super>−7</super>), PF01541·PF07282는 무신호. homolog <b>R152→R395, E177→E423</b> 정확 일치. "
        "원문 Method의 «AsCas12f1 position 364»는 문헌 촉매 삼중주(D225/E324/D401; Wu 등 2023에서 D364A는 활성 유지)와 불일치하고, 우리 정렬에서 D364→T360이다. "
        "AlphaFold DB v6 <b>AF-A0A6N7XIU3-F1</b>(전체 pLDDT 84.88)은 템플릿 <b>1YWL·1YD6·1ZG2·4XLG</b>로 만들어졌고 1YD6(UvrC)·4XLG(Slx1)가 GIY-YIG 뉴클레아제이므로 I-TevI TM 0.50 비교는 부분 순환이다. "
        "(2) <b>AF3 15모델.</b> 가이드를 넣은 <b>guide(템플릿 ON)</b>와 <b>템플릿-프리</b> 작업은 거의 구별되지 않는다: ipTM <b>0.67–0.68</b> vs <b>0.64–0.67</b>, pTM 0.65–0.67 vs 0.64–0.66, chain-pair ipTM A–B <b>0.78–0.79</b> vs <b>0.73–0.77</b>, A–D <b>0.66–0.67</b> vs <b>0.62–0.66</b>, A–C <b>0.56–0.59</b> vs <b>0.54–0.57</b>, PAE 최소 A→D <b>1.87–2.22 Å</b> vs <b>2.14–2.83 Å</b>, A→B 2.02–2.22 vs 2.35–2.96 Å, A→C 2.27–2.52 vs 2.53–3.23 Å, 단백질 Cα pLDDT 76.89–77.24 vs 76.23–76.82, "
        "GIY-YIG(372–462) Cα pLDDT <b>71.12–72.29</b> vs <b>72.03–73.08</b>, sgRNA pLDDT 47.51–49.85 vs 44.34–48.96, DNA pLDDT 58.06–60.53 vs 54.94–58.00. "
        "<b>셔플 가이드</b>는 ipTM <b>0.14(5/5)</b>, pTM 0.37–0.38, pair ipTM A–B 0.10–0.16, A–C 0.10–0.16, A–D 0.11–0.14, PAE 최소 A→D 20.76–24.38 Å, A→B 19.89–26.39 Å, A→C 20.15–26.08 Å, sgRNA 25.21–26.68, DNA 29.52–32.24, 단백질 Cα 69.11–70.06, GIY-YIG Cα 69.19–71.01이다. "
        "따라서 가이드 특이적 조립 신호는 두 가이드 작업 모두에서 <b>5/5 완전 분리</b>(셔플 대비 ipTM +0.50~+0.54)이며 템플릿을 모두 제거해도 유지된다(notpl−guide 평균 ipTM −0.018). "
        "(3) <b>기하 주의점.</b> 가이드 10/10 모델에서 20-nt sgRNA 스페이서는 <b>chain B(nt 4–23)</b>와 20/20 염기쌍을 이루고 chain C는 0/20이며, B–C 이중가닥은 20-bp protospacer에서 풀려(0/20) 12-bp 측면 이중가닥만 남는다(12/35). 셔플 5/5에서는 35/35 B–C 이중가닥이 그대로이고 guide–DNA 쌍은 0이다. "
        "그러나 참조 PDB 8J12에서는 TTN 유사 PAM(TTA)이 displaced strand의 spacer-identical protospacer 5′에 있고 guide는 상보 가닥에 붙는데, 입력 설계는 TTA를 spacer-complementary 가닥(chain B)의 reverse-complement protospacer 5′에 두었다 — <b>PAM–protospacer 가닥 극성이 8J12와 반대</b>이므로 guide–chain B 쌍은 정상 target-strand/PAM 인식으로 읽을 수 없다. "
        "(4) <b>촉매 자리 거리.</b> R395–DNA는 guide 4.59–7.97 Å, notpl 3.01–8.70 Å(m2 3.01, m4 3.34, m0 4.16, m3 4.29, m1 8.70), E423–DNA는 notpl 6.17–13.63 Å(m0 6.17). "
        "<b>셔플 대조군도 4/5 모델에서 R395/E423에 물리적으로 스친다(m0 R395–B 4.72 / E423–B 2.89 Å; m2 4.22/2.14; m3 4.14/3.65; m4 R395–C 2.12 Å; m1 14.78 Å)</b> — 단순 원자 간 거리 지표만으로 촉매 활성·표적 결합을 주장할 수 없다. "
        "(5) <b>템플릿.</b> 템플릿 ON 작업의 4개 템플릿은 모두 단백질 전용 — 7L48(Cas12f; query 198–377), 7C7L(Cas14a.1; 204–377), 5IVA(LptE; 203–318), 2N8X(LptE; 203–278) — 이며 GIY-YIG 포락선 372–462와의 겹침은 최대 6잔기, GIY-YIG 뉴클레아제 템플릿은 없다. 템플릿-프리 작업에는 템플릿이 0개다. AF3 모델의 템플릿 순환 우려는 독립 템플릿-프리 작업으로 해소된다.", "abstract"))
    st.append(P(
        "<b>결론.</b> AF3는 Cas12f sgRNA 대리와 TTN dsDNA에 대해 <b>템플릿-독립적이고 가이드-의존적인 in silico 조립 신호</b>를 보인다: 전체 ipTM 0.64–0.68 vs 0.14, PAE 최소 2–3 Å vs 20–26 Å, 가이드 10/10(GO 5/5 + 템플릿-프리 5/5) vs 셔플 5/5. "
        "그러나 <b>촉매적 DNA 절단을 입증하지 않고</b>, 융합 고유의 (미공개) guide RNA에 의한 표적 인식이나 생산적 target-strand 쌍을 입증하지 않으며, R395/E423 부근의 원자 거리는 작업을 분리하지도 활성을 말하지도 못한다. "
        "in vitro 절단은 미검증이고 작업당 seed가 1개이므로 작업 내 5모델은 독립 생물학적 반복이 아니다.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P("<b>키워드:</b> Claude Conjecture #282 · Cas12f · Cas12f1 · GIY-YIG · T5orf172 · PF10544 · RuvC 퇴화 · AlphaFold 3 · AlphaFold Server · 템플릿-프리 대조 · R395/E423 · 구조 감사", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #282 독립 컴퓨테이션 감사 — 퇴화 RuvC와 융합 GIY-YIG 도메인을 가진 Cas12f형 phage 단백질: AF3 3작업 15모델 가이드 특이적 조립 시험(템플릿-프리 대조 포함)"],
        ["저자 · ORCID", "길보다 (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음"],
        ["상태", "로컬 git 저장소, 단일 로컬 커밋 — 외부 push·Release·DOI 없음 (local build pending release / DOI pending)"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-27 (KST) Phase 1 공개 스냅샷 + 2026-12-28 (KST) AF3 3작업(15모델)"],
        ["AF3 입력", "실행 3건: <code>…guide_TTNdsDNA</code> 526 aa+sgRNA 224 nt+NTS/TS 35 bp (seed 282001, 템플릿 ON) · <code>…_noTpl</code> 동일 서열 (seed 282004, <code>useStructureTemplate:false</code>) · <code>…_scrambled_guide</code> 역순 20-nt 스페이서 (seed 282002, 템플릿 ON) — 각 5모델. 단량체(282003)·도메인 단독(282005) 입력은 준비만 하고 미제출"],
        ["AF3 체인 귀속", "<b>A = 단백질(526 aa, 526 tokens) · B = DNA 35 nt = 입력 NTS(35 tokens) · C = DNA 35 nt = 입력 TS(35 tokens) · D = sgRNA 224 nt(224 tokens)</b> — 출력 mmCIF 서열과 full-data 토큰 수로 15/15 검증"],
        ["템플릿", "템플릿 ON(guide·scr): 단백질 전용 4개 — 7L48 Cas12f, 7C7L Cas14a.1, 5IVA LptE, 2N8X LptE (query 198–377; GIY-YIG 372–462 겹침 6잔기, GIY-YIG 템플릿 없음). 템플릿-프리(notpl): <code>templates/</code> 없음, <code>_ma_template</code> 0줄"],
        ["라이선스", "코드 MIT · 문서·표·그림 CC BY 4.0 · AF3 파생 데이터는 AlphaFold Server Output Terms of Use"],
        ["정직성 고지", "검색된 공개 인덱스(Zenodo·GitHub·Europe PMC·OpenAlex·Crossref·웹, 2026-12-27)에서 #282 선행 감사 0팀 — 우선권 주장 아님(X 미검색). guide RNA는 8J12 AsCas12f1 sgRNA 대리(원문의 146-column CM 비공개). 촉매 절단 미검증. 대리 dsDNA의 PAM–protospacer 가닥 극성은 8J12와 반대."],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", f"2026-12-28<br/><b>업데이트: {UPDATE_TS}</b>",
         "초판(로컬 전용 패키지, <code>publish/cas12f-giyyig-282-audit/</code>; 미투고 · DOI pending). "
         "Phase 1 재검증(Table S1 대표 융합 526 aa, R395/E423, PF10544 372–462, RuvC-I D225→S233, E324/D401 공백, Zn-finger 소실, homolog R152→R395/E177→E423, AFDB 템플릿 순환 1YD6/4XLG, Method «364» 불일치). "
         "AF3 <b>3작업 × 5모델 = 15모델</b> — 가이드 템플릿 ON(282001), 가이드 템플릿-프리(282004), 셔플 가이드 템플릿 ON(282002); 체인 귀속 15/15 재확인(A 단백질, B DNA NTS, C DNA TS, D sgRNA); 신뢰도·PAE·pLDDT·접촉·촉매 자리 기하 전수 재계산; 템플릿 순환 우려를 없애기 위해 템플릿-프리 대조 추가; 가닥 극성 및 원자 거리 주의점 기록. 그림 1–4(300 dpi PNG+PDF), 15모델 전체 표(표 A1), 주장별 판정(표 B1), 용어(표 C1)."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 3작업(15모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #282가 주장하는 것"))
    st.append(P(
        "Claude Conjecture #282(Anthropic, 버전 2, 2026-12-17; <code>conjectures.claude.com/genome-gazing/282</code>; status conjecture/Open; "
        "<code>content_sha256 7f74eb36…3efe</code>)의 제목은 «Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain»이다[1]. 원문 카드 문구는 "
        "«33개 전장 융합 단백질 모두에서 보통의 Cas12 핵산분해효소 도메인(RuvC)은 첫 촉매 Asp를 잃었고, GIY-YIG 도메인은 활성부위 motif를 유지한다»이다. 원문이 든 근거는 다음과 같다.", "body"))
    t_claims = [
        ["#", "난제 #282 주장", "원문 수치·근거"],
        ["C1", "융합 계통·규모", "33 full-length fusions(68 loci, 50 groups@90 % id), unfused 40, outgroup 12, active Cas12f1 25; 융합 대표와 25–100 % 동일."],
        ["C2", "RuvC 퇴화", "RuvC-I Asp: active Cas12f1 <b>22/25</b> vs fusions <b>0/33</b>, unfused 0/40. zinc finger 74/77 vs 0/33(RuvC-III motif 0/33). «대체 산성 잔기는 AsCas12f1 position 364에서 탐색»."],
        ["C3", "GIY-YIG 도메인", "대표 융합 core는 HHsearch 99.8 % Cas12f1, C-말단 T5orf172 98.2 %; 활성부위 <b>6잔기 33/33</b>; 평균 identity 39 %; 32/33이 한 clade(branch support 0.999); Mantel r=0.48."],
        ["C4", "구조 대조", "AFDB <b>A0A6N7XIU3</b>(214 aa) GIY-YIG 도메인을 I-TevI R27A(<b>1LN0</b>)에 TM-align → <b>TM 0.50</b>; homolog 30.4 % identical over 13 % of the fusion; 융합 R395/E423 ↔ I-TevI R27/E75 (homolog R152/E177)."],
        ["C5", "guide RNA scaffold", "146-column CM으로 55/68 융합 loci, 372/558 unfused, 0/969 기타 Cas12; repeat 양끝 16/540 vs 중앙 117/1,560 (P=9×10<super>−5</super>)."],
        ["C6", "유전체 맥락", "4 kb flank 11 loci 중 integrase/recombinase 4, phage gene 2, 다른 cas 0; array 9/22 vs 38/218; 22/41 vs 34/72."],
        ["C7", "spacer·PAM", "14/201 융합 spacer가 source contig 밖 DNA에 매치(reversed 0) → <b>TTN이 13/14</b> 앞섬; unfused 47/122(P=10<super>−4</super>); 메타게놈 637 run에서 67/80."],
        ["한계", "원문 스스로 인정", "«Six indirect tests did not find the genomic traces expected from cutting, and cleavage itself has not been measured.» TTN은 host 편향일 수 있고, scaffold 공유가 guide가 GIY-YIG를 이끈다는 증거는 아니다."],
    ]
    st.append(table_block(3, "난제 #282의 핵심 주장(원문 요약)", make_table(t_claims, [26, 84, 393], font_size=6.5, leading=8.8)))

    st.extend(h2("1.2 이 감사의 범위와 선행 감사 원장"))
    st.append(P(
        "이 패키지는 공개 기록과 AlphaFold Server로 계산 가능한 질문만 다룬다: (i) Table S1에서 대표 융합을 특정하고 퇴화 RuvC·융합 PF10544 도메인·R395/E423이 재현되는가? "
        "(ii) AF3가 Cas12f sgRNA 대리와 TTN dsDNA의 <b>가이드 의존적 조립</b>을 지지하는가 — 셔플 가이드 음성 대조와 템플릿-프리 대조에 비추어? "
        "33개 융합 집단 통계·covariance model·spacer 검색은 데이터가 비공개여서 재현하지 않으며([미확인]), in vitro 절단 활성은 시험하지 않는다.", "body"))
    st.append(P(
        "<b>선행 감사 원장(2026-12-27, 열거한 공개 인덱스 범위).</b> GitHub repo 검색 8종(대부분 0; «conjecture 282» 1건은 무관 수학 repo), GitHub issues 0, "
        "Zenodo «Claude Conjectures» 36건 중 #282 없음·주제어 0, Europe PMC «Claude Conjecture» 1건(리뷰 논문, 감사 아님)·«Cas12f» AND «GIY-YIG» 1건(2022 리뷰), "
        "OpenAlex는 익명 질의 3종이 429(rate limit)로 부분 완료, Crossref 상위 히트는 고전 GIY-YIG 구조·리뷰뿐. 일반 웹의 atomgrants 그랜트 미러·번역 기사·DIAMOND 위키는 감사가 아니다. "
        "X/Bluesky는 미검색이다. <b>결론: 검색된 공개 인덱스 범위에서 선행 감사 0팀 — 우선권 주장이 아니다.</b>", "body"))
    t_prior = [
        ["소스", "검색(2026-12-27)", "#282 관련 발견", "판정"],
        ["<b>GitHub</b>", "repo 8종 + issues 4종", "«conjecture 282» 1건 = 무관 Novikov 수학 repo; 나머지 0", "<b>0팀</b>"],
        ["<b>Zenodo</b>", "«Claude Conjectures» 36건 + 주제어 7종", "#282 없음 · Cas12f/GIY-YIG/A0A6N7XIU3/IMG_3300015360 0", "<b>0팀</b>"],
        ["<b>Europe PMC</b>", "«Claude Conjecture» · 282 · Cas12f GIY-YIG 등 8종", "리뷰 1건(270 Conjectures)만; #282 감사 0; A0A6N7XIU3 0", "<b>0팀</b>"],
        ["<b>OpenAlex</b>", "5질의(3질의 429 rate limit)", "무관 리뷰 2건·15건뿐; A0A6N7XIU3 0", "<b>0팀</b>(부분)"],
        ["<b>Crossref</b>", "4질의", "GIY-YIG 고전 구조·리뷰(2000년대)뿐; A0A6N7XIU3 0", "0팀"],
        ["<b>일반 웹</b>", "site:postprint.net · «Cas12f» «GIY-YIG» fusion phage", "그랜트 미러·번역 기사·bbuchfink/diamond wiki(DIAMOND 사용 목록에 #282)", "감사 아님"],
        ["<b>X/Bluesky</b>", "미검색", "—", "<b>[미확인]</b>"],
    ]
    st.append(table_block(4, "선행 감사 원장 — 검색된 공개 인덱스 범위에서 0팀(우선권 주장 아님)", make_table(t_prior, [54, 124, 248, 77], font_size=6.3, leading=8.5)))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 Phase 1 — 공개 기록 재검증 (<code>scripts/00_phase1_recompute.py</code>)"))
    st.append(P(
        "모든 입력은 2026-12-27(KST) 공개 스냅샷이다(<code>research/cas12f-giyyig-282/data/</code>, 재배포하지 않음): 난제 페이지 JSON·사이트 인덱스, Altae-Tran 등 2023 Science[2] Table S1(PMC10910872; <code>NIHMS1969090-supplement-Table_S1.tsv</code>, 127,994행, 열 <code>c30_id … aa_seq</code>), "
        "UniProt AsCas12f1 <b>A0A2U3D0N8</b>(422 aa; active site D225·E324·D401, zinc-binding C372·C375·C391·C394), homolog <b>A0A6N7XIU3</b>(214 aa, <i>Tissierella pigra</i>, FYJ83_10815), "
        "AlphaFold DB v6 <b>AF-A0A6N7XIU3-F1</b>, Pfam HMM PF10544(T5orf172)·PF01541(GIY-YIG)·PF07282(OrfB_Zn_ribbon, Pfam 37.0), RCSB PDB <b>8J12</b>(AsCas12f1–sgRNA–target DNA, Hino 등 2023 Cell[4]) entity 서열.", "body"))
    st.append(P(
        "<b>Table S1 스캔:</b> 길이 ≥430 aa이고 <code>seq[394]==R</code>, <code>seq[422]==E</code>인 행을 세고(47행) PF10544(pyhmmer)로 스캔. <b>HMM 스캔:</b> 후보 서열에 PF10544·PF01541·PF07282. "
        "<b>국소 정렬:</b> Biopython PairwiseAligner, BLOSUM45, local, open gap −11, extend gap −1로 AsCas12f1·homolog 잔기 번호를 후보에 매핑. "
        "<b>AFDB 템플릿:</b> mmCIF의 <code>_ma_template_ref_db_details</code> 루프. <b>8J12 대조:</b> entity 2/3(38-nt DNA), entity 4(224-nt sgRNA) 서열에서 spacer-identical·spacer-complementary 구간과 상류 TTA 위치 확인.", "body"))

    st.extend(h2("2.2 Phase 2 — AlphaFold Server 작업 3종(각 5모델)과 체인 귀속 검증"))
    st.append(P(
        "세 AF3 작업(<code>alphafoldserver</code> dialect v3, seed 1개, <b>작업당 모델 5개</b>)은 대표 융합 <b>526 aa</b>와 PDB 8J12 AsCas12f1 sgRNA <b>224 nt</b>(5′ 골격 204 nt + 3′ 스페이서 20 nt <code>GGAAAUUAGGUGCGCUUGGC</code>)를 구조적 대리로 쓰고, "
        "5′-TTA(TTN) PAM을 둔 35-bp dsDNA를 사용했다. 제출된 <code>*_job_request.json</code>과 <code>inputs/af3_*.json</code>의 이름·seed·사슬 서열·토큰 수가 3/3 일치함을 스크립트가 확인했다. 단량체(seed 282003)·GIY-YIG 도메인 단독(seed 282005) 입력은 <b>준비만 하고 제출하지 않았다</b> — 이 감사는 복합체 3작업(15모델)만 실행했다.", "body"))
    t_runs = [
        ["키", "AF3 작업 이름", "구성(토큰 820)", "seed", "템플릿·역할"],
        ["<code>guide</code>", "cas12f_giyyig282_repfusion_guide_TTNdsDNA", "융합 526 aa + sgRNA 224 nt(일치 스페이서) + DNA 35 nt + DNA 35 nt", "282001", "<code>useStructureTemplate: true</code> · 가이드·템플릿 ON"],
        ["<code>notpl</code>", "cas12f_giyyig282_repfusion_guide_TTNdsDNA_noTpl", "동일 서열", "282004", "<code>useStructureTemplate: false</code> · 템플릿-프리 대조(templates/ 없음)"],
        ["<code>scr</code>", "cas12f_giyyig282_repfusion_scrambled_guide", "같은 단백질·DNA + sgRNA(역순 20-nt 스페이서 <code>CGGUUCGCGUGGAUUAAAGG</code>)", "282002", "<code>useStructureTemplate: true</code> · 셔플 가이드 음성 대조"],
    ]
    st.append(table_block(5, "AF3 작업 3종(입력·시드·템플릿)", make_table(t_runs, [38, 138, 150, 34, 143], font_size=6.0, leading=8.2)))
    st.append(P(
        "35-nt DNA 서열(설계 = 출력): <b>chain B</b> 5′-<code>TTAGCCAAGCGCACCTAATTTCCTAAATTAGAAAA</code>-3′(입력 «NTS»; TTA + 스페이서 reverse-complement + 12-nt 3′ flank) / "
        "<b>chain C</b> 5′-<code>TTTTCTAATTTAGGAAATTAGGTGCGCTTGGCTAA</code>-3′(입력 «TS»; B의 reverse complement; 13–32번 위치에 스페이서 same-sense).", "note"))
    st.append(P(
        "<b>체인 귀속(추정 아님, 검증).</b> AF3 출력 체인 순서는 15모델 모두 <b>A = 단백질(526 aa), B = DNA 35 nt(입력 NTS), C = DNA 35 nt(입력 TS), D = sgRNA 224 nt</b> — 입력 JSON 순서(단백질, RNA, DNA, DNA)가 아니다. "
        "스크립트는 모델마다 CIF에서 읽은 서열이 기대 단백질·NTS·TS·guide/scr RNA와 같고 토큰 수가 A 526, B 35, C 35, D 224임을 assert한다. "
        "<code>summary_confidences</code> 행렬은 [A, B, C, D] 순서이므로 A–D가 단백질–sgRNA 인터페이스, A–B·A–C가 단백질–NTS·단백질–TS 인터페이스다.", "body"))

    st.extend(h2("2.3 재계산 지표 (<code>scripts/01_analyze_af3_15models.py</code>)"))
    st.append(P(
        "<b>신뢰도:</b> <code>iptm</code>, <code>ptm</code>, <code>ranking_score</code>, <code>has_clash</code>, <code>fraction_disordered</code>, <code>chain_pair_iptm</code>, <code>chain_pair_pae_min</code>(«행 i → 열 j», 예: A→D = 단백질 행, sgRNA 열). "
        "<b>pLDDT:</b> 체인별 원자 평균(sgRNA D; DNA B+C 합산; NTS B·TS C 각각), 단백질 <b>Cα</b> 평균(1–526 전체, core 1–371, 1–197, 198–371, <b>GIY-YIG 372–462</b>, C-말단 꼬리 463–526), sgRNA 뉴클레오타이드별(골격 1–204 vs 스페이서 205–224), 잔기별 프로파일(mmCIF B_iso). "
        "<b>기하(mmCIF 중원자):</b> A–D·A–B·A–C·B–C·D–B·D–C 최소거리, 단백질–핵산 원자 쌍 <1.5·<2.0 Å 수, 접촉 잔기(<4.0 Å)와 core/GIY/tail 분포. "
        "<b>촉매 자리:</b> R395·E423의 DNA(B+C), B, C 각각에 대한 최소 중원자 거리, DNA 인산(P/OP1/OP2) 거리, sgRNA 거리, Cα–DNA 거리. "
        "<b>염기쌍 상태:</b> 스페이서 205+k vs B 23−k(k=0…19, B와의 반평행 쌍), 스페이서 205+k vs C 13+k, B_i vs C_{36−i}(35쌍; B4–23 protospacer, B24–35 flank)의 염기 원자 <4.5 Å 쌍 수. "
        "<b>구조 비교:</b> Kabsch 중첩 후 core 1–371·하위 영역·GIY-YIG 372–462·꼬리 463–526·전체·core 적합 후 GIY-YIG(도메인 방향)의 Cα RMSD. "
        "<b>통계:</b> 작업당 모델 5개는 seed 1개를 공유하므로 독립 생물학적 반복이 아니다. 5 대 5 완전 분리의 정확 순열확률(단측) 1/C(10,5)=0.0040은 서술적 규모로만 제시한다.", "body"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 Phase 1 — 대표 융합, 퇴화 RuvC, 융합 GIY-YIG (그림 2; 표 6)"))
    st.append(P(
        "<b>대표 융합은 Table S1의 한 행에 특정된다.</b> Table S1[2]의 127,994개 대표서열 중 430 aa 이상이면서 395번 R·423번 E를 가진 행은 <b>47개</b>다. 이 47개를 PF10544 HMM으로 스캔하면 히트는 <b>단 하나</b>: "
        "<code>IMG_3300015360&amp;&amp;0163144_10299037&amp;&amp;10_1591_-1</code>(526 aa; SHA-256 <code>99b164e5…c1dae</code>). AsCas12f1에 대한 BLOSUM45 점수는 218(306 정렬열 중 85 동일, 27.8 %), homolog A0A6N7XIU3에 대해서는 106(50/156 동일, 32.1 %, 526 aa의 29.7 % 커버)이며, "
        "<b>homolog R152→R395, E177→E423</b>이 정확히 매핑된다 — 원문 Fig. 2a 캡션(«Arg152 and Glu177»)과 R395/E423에 부합. 원문은 accession을 직접 적지 않으므로 이 귀속은 추론(모든 기준을 동시에 만족하는 유일한 Table S1 서열)이다.", "body"))
    st.append(P(
        "<b>퇴화 RuvC 재현.</b> AsCas12f1 촉매 삼중주 <b>D225/E324/D401</b>[3]은 <b>S233</b>(비산성 — 대체 산성 잔기 불보존)으로 매핑되고 <b>E324·D401은 정렬 공백</b>이다(RuvC-II·III 소실/치환). zinc finger C372/C375/C391/C394 중 <b>C372→C368</b>만 정렬되고 PF07282(OrfB_Zn_ribbon)는 무신호. "
        "PF10544는 후보의 <b>372–462(91 aa; 정렬 373–458; 도메인 점수 16.9, i-E 3.9×10<super>−7</super>)</b>에 히트하고 PF01541(GIY-YIG)·PF07282는 무신호다. "
        "<b>원문 불일치:</b> 원문 Method의 «AsCas12f1 position 364»는 문헌 촉매 삼중주 D225/E324/D401과 다르고 Wu 등 2023[3]에서 D364A는 활성을 유지한다; 우리 정렬에서 D364→T360(촉매 잔기 아님)이다.", "body"))
    st.append(P(
        "<b>AFDB 템플릿 순환.</b> AlphaFold DB v6 <b>AF-A0A6N7XIU3-F1</b>(214 aa; 전체 pLDDT 84.88; pLDDT ≥90 53.3 %)의 <code>_ma_template_ref_db_details</code>는 <b>1YWL·1YD6·1ZG2·4XLG</b>. 1YD6은 <i>Bacillus caldotenax</i> UvrC GIY-YIG 도메인, 4XLG는 <i>Candida glabrata</i> Slx1–Slx4 GIY-YIG 뉴클레아제다. "
        "1LN0(I-TevI) 자체는 템플릿이 아니지만 모델의 GIY-YIG fold가 GIY-YIG 템플릿 위에 만들어졌으므로 원문의 <b>TM 0.50 vs 1LN0은 부분 순환</b>이다. 대표 융합은 UniProt/AFDB 항목이 없어(AF3 모델만 존재) 이 순환에서 자유롭다.", "body"))
    t_p1 = [
        ["#", "주장", "재검증 결과", "판정"],
        ["1", "33 full-length fusions · 68 loci · 50 groups · 40 unfused · 12 outgroup · 25 Cas12f1", "33개 집합 비공개", "<b>[미확인]</b>"],
        ["2", "RuvC-I Asp 22/25 vs 0/33; zinc finger 74/77 vs 0/33; RuvC-III 0/33", "대표 융합: D225→<b>S233</b>, E324/D401 공백, Zn Cys 1/4, PF07282 무신호", "<b>지지</b>(대표)"],
        ["3", "C-말단 T5orf172(PF10544); 활성부위 6잔기 33/33; 평균 39 % id; clade 32/33", "PF10544 372–462, 점수 16.9, i-E 3.9×10<super>−7</super>; 33개 세트 비공개", "<b>도메인 지지</b> / 33세트 [미확인]"],
        ["4", "AFDB A0A6N7XIU3 vs 1LN0 TM 0.50; homolog R152/E177", "템플릿 1YWL·1YD6·1ZG2·4XLG(1YD6·4XLG = GIY-YIG) → <b>템플릿 순환</b>; R152→R395, E177→E423", "<b>부분·순환</b>"],
        ["5", "scaffold 55/68 · 146-col CM · TTN 13/14 · spacer 14/201", "CM·서열 비공개; TTN 재현 불가", "<b>[미확인]</b>"],
        ["6", "11 loci flank 유전자 · array 9/22 vs 38/218 · 메타게놈 67/80", "데이터 비공개", "<b>[미확인]</b>"],
        ["7", "Method «AsCas12f1 position 364» 대체 산성 잔기", "D364→T360; 문헌 삼중주 D225/E324/D401 (D364A 활성)", "<b>원문 불일치</b>"],
        ["8", "절단 활성", "원문 스스로 미측정", "<b>미검증</b>"],
    ]
    st.append(table_block(6, "Phase 1 주장별 재검증 요약", make_table(t_p1, [14, 150, 236, 103], font_size=6.2, leading=8.4)))
    st.append(figure_block(2, "fig2_phase1_reverification.png",
                           "Phase 1 재검증 — (A) 526-aa 도메인 구조·촉매 매핑, (B) BLOSUM45 정렬, (C) AF3 템플릿 커버리지(템플릿 ON 작업)와 AFDB 템플릿 순환, (D) Table S1 선택 깔때기(127,994 → 47 → 1)"))

    st.extend(h2("3.2 AF3 작업 검증·템플릿·체인 맵"))
    st.append(P(
        "세 작업의 job-request JSON은 패키지 <code>inputs/</code>와 일치한다(이름, seed 282001/282004/282002, 단백질 526 aa, sgRNA 224 nt, DNA 35 nt ×2, 820 토큰, dialect alphafoldserver v3, <code>useStructureTemplate</code> true/true/false). "
        "체인 맵 <b>A 단백질 / B DNA(NTS) / C DNA(TS) / D sgRNA</b>는 15모델 모두에서 CIF 서열(526 aa, 35 nt, 35 nt, 224 nt)과 토큰 수로 검증했다.", "body"))
    st.append(P(
        "<b>템플릿.</b> 템플릿 ON 두 작업은 같은 단백질 전용 템플릿 4개를 썼다: <b>7L48</b>(Cas12f; query 198–377), <b>7C7L</b>(Cas14a.1; 204–377), <b>5IVA</b>(LptE; 203–318), <b>2N8X</b>(LptE; 203–278). "
        "GIY-YIG 포락선 372–462와의 겹침은 <b>최대 6잔기(372–377)</b>이고 GIY-YIG 뉴클레아제 템플릿은 없다 — AFDB homolog 모델과 대조적이다. 템플릿-프리 작업(<code>notpl</code>)은 <b><code>templates/</code> 디렉터리 없음, mmCIF 5개 모두 <code>_ma_template</code> 0줄</b>이다. 따라서 템플릿-프리 대조는 AF3 모델의 템플릿 순환 우려를 직접 해소한다.", "body"))

    st.extend(h2("3.3 전체·인터페이스 신뢰도 (그림 1; 표 7; 표 A1)"))
    t_ranges = [
        ["지표", "가이드 · 템플릿 ON<br/>(282001)", "가이드 · 템플릿-프리<br/>(282004)", "셔플 가이드 · 템플릿 ON<br/>(282002)", "분리"],
        ["ipTM", "<b>0.67–0.68</b> (평균 0.672)", "<b>0.64–0.67</b> (0.654)", "<b>0.14</b> (5/5; 0.140)", "가이드·noTpl 5/5 &gt; scr"],
        ["pTM", "0.65–0.67", "0.64–0.66", "0.37–0.38", "5/5"],
        ["has_clash", "0.0 (5/5)", "0.0 (5/5)", "0.0 (5/5)", "—"],
        ["chain-pair ipTM <b>A–B (NTS)</b>", "<b>0.78–0.79</b>", "<b>0.73–0.77</b>", "0.10–0.16", "5/5"],
        ["chain-pair ipTM <b>A–C (TS)</b>", "0.56–0.59", "0.54–0.57", "0.10–0.16", "5/5"],
        ["chain-pair ipTM <b>A–D (sgRNA)</b>", "<b>0.66–0.67</b>", "<b>0.62–0.66</b>", "0.11–0.14", "5/5"],
        ["PAE 최소 <b>A→D</b>", "<b>1.87–2.22 Å</b>", "<b>2.14–2.83 Å</b>", "<b>20.76–24.38 Å</b>", "5/5"],
        ["PAE 최소 A→B", "2.02–2.22 Å", "2.35–2.96 Å", "19.89–26.39 Å", "5/5"],
        ["PAE 최소 A→C", "2.27–2.52 Å", "2.53–3.23 Å", "20.15–26.08 Å", "5/5"],
        ["pLDDT 단백질 Cα", "<b>76.89–77.24</b>", "<b>76.23–76.82</b>", "<b>69.11–70.06</b>", "5/5"],
        ["pLDDT core 1–371 Cα", "84.30–84.63", "83.38–84.02", "73.62–74.53", "5/5"],
        ["pLDDT <b>GIY-YIG 372–462 Cα</b>", "<b>71.12–72.29</b>", "<b>72.03–73.08</b>", "<b>69.19–71.01</b>", "5/5"],
        ["pLDDT 꼬리 463–526 Cα", "40.91–41.63", "40.38–42.26", "40.63–43.92", "겹침(낮음)"],
        ["pLDDT <b>sgRNA (D)</b>", "<b>47.51–49.85</b>", "<b>44.34–48.96</b>", "<b>25.21–26.68</b>", "5/5"],
        ["pLDDT DNA (B+C)", "<b>58.06–60.53</b>", "<b>54.94–58.00</b>", "<b>29.52–32.24</b>", "5/5"],
        ["pLDDT NTS (B) / TS (C)", "69.21–71.05 / 47.02–50.11", "65.06–66.95 / 44.19–49.18", "29.49–32.26 / 29.55–32.22", "5/5"],
        ["pLDDT sgRNA 골격 / 스페이서", "45.44–48.02 / 68.0–69.3", "42.58–47.54 / 61.1–63.4", "25.81–27.41 / 18.4–20.1", "5/5"],
        ["fraction_disordered", "0.05–0.07", "0.03–0.08", "0.11–0.13", "—"],
    ]
    st.append(table_block(7, "AF3 15모델 신뢰도·pLDDT 요약(원시 출력 재계산)", make_table(t_ranges, [104, 92, 92, 92, 103], font_size=6.0, leading=8.2, pad_lr=2.6)))
    st.append(P(
        "<b>가이드 작업 10/10이 셔플 5/5와 완전 분리되고, 템플릿-프리 작업은 템플릿 ON과 사실상 같은 신뢰도다.</b> 전체 ipTM은 가이드 <b>0.67–0.68</b>, 템플릿-프리 <b>0.64–0.67</b> vs 셔플 <b>0.14</b>(+0.50~+0.54). pTM, 모든 chain-pair ipTM, 세 PAE 최소, 모든 pLDDT에서 같은 분리가 보인다. "
        "템플릿 제거 비용은 거의 없다: 평균 ipTM −0.018, 평균 pTM −0.014, 평균 pair ipTM A–D −0.022, GIY-YIG Cα pLDDT는 템플릿 없이 오히려 소폭 높다(72.0–73.1 vs 71.1–72.3). "
        "셔플 가이드는 sgRNA(25.2–26.7, 스페이서 18–20)와 DNA(29.5–32.2)를 잘 해석하지 못하고, 가이드 모델은 DNA 55–61, sgRNA 44–50(8J12 골격이 가장 낮음 — 대리이므로 예상됨), 단백질 core 83–85를 준다. C-말단 꼬리 463–526은 모든 작업에서 무질서(pLDDT ~41–44)하다.", "body"))
    st.append(P(
        "<b>입체 주의:</b> 15모델 모두 <code>has_clash = 0.0</code>이지만 단백질–sgRNA 최소 중원자 거리는 <b>0.56–1.61 Å</b>(guide), 0.87–1.24 Å(notpl), 0.56–1.27 Å(scr)이고 모델당 단백질–sgRNA 원자 쌍 <2 Å가 4–20개(셔플 최대 42개)다. AF3의 clash 플래그는 이런 근접을 포착하지 못하므로 유리한 결합 기하로 읽지 않는다.", "body"))
    st.append(figure_block(1, "fig1_af3_15model_benchmark.png",
                           "AF3 #282 3작업 15모델 벤치마크 — (A) 전체 ipTM·pTM, (B) chain-pair ipTM A–D/A–B/A–C, (C) PAE 최소, (D) 단백질·GIY-YIG Cα pLDDT, (E) sgRNA·DNA pLDDT, (F) 구조 수렴 RMSD"))

    st.extend(h2("3.4 guide–DNA 쌍: 스페이서는 chain B와 붙는다 — 가닥 극성 주의 (그림 3)"))
    st.append(P(
        "<b>가이드 10/10 모델</b>에서 20-nt sgRNA 스페이서(nt 205–224)는 <b>chain B 뉴클레오타이드 4–23</b>과 <b>20/20</b> 염기 원자 접촉(<4.5 Å; 최소 2.4–2.9 Å)을 이루고 <b>chain C와는 0/20</b>이다. "
        "B–C 이중가닥은 20-bp protospacer에서 풀려(B4–23/C13–32: <b>0/20</b>) 12-bp 측면 이중가닥만 남고(B24–35/C1–12: 12/12), chain C는 sgRNA에서 guide 10.6–13.7 Å, notpl 2.7–12.3 Å 떨어져 있다(notpl1의 2.7 Å은 단일 인산 근접; C와의 염기쌍은 전 모델 0/20). "
        "<b>셔플</b> 모델에서는 35-bp B–C 이중가닥이 그대로 유지되고(<b>35/35</b>; protospacer 20/20 + flank 12/12), sgRNA 스페이서는 어느 가닥과도 0쌍이며 sgRNA 전체가 DNA에서 6.4–22.9 Å 떨어져 있다. 즉 AF3는 일치 가이드에서만 R-loop 유사 구조를 만들며, 템플릿 없이도 20/20·12/35가 5/5 재현된다.", "body"))
    st.append(P(
        "<b>가닥 극성 주의(해석에 중요).</b> 참조 PDB 8J12(AsCas12f1–sgRNA–target DNA)에서 sgRNA 스페이서는 entity 2(17/20 일치; target strand)에 상보적이고 entity 3[13–31](displaced strand)과는 동일하며, TTN 유사 PAM <b>TTA는 entity 3의 10–12번, spacer-identical protospacer의 5′</b>에 있다. "
        "AF3 입력 설계는 TTA를 <b>reverse-complement</b> protospacer의 5′에 둔 chain B(<code>TTAGCCAAGCGCA…</code>, 스페이서에 상보적인 가닥)에 놓았고, spacer-sense인 chain C(<code>TTTTCTAATTTAGG…</code>)에는 PAM이 없다. "
        "즉 입력의 가닥 표기(«NTS»=스페이서 상보 가닥 B, «TS»=스페이서 same-sense 가닥 C)는 guide 기준으로 <b>뒤바뀌어 있고</b> PAM–protospacer 극성이 8J12와 반대다. "
        "guide가 chain B와 붙고 chain C가 밀려나는 것은 이 입력의 화학적 귀결이므로 <b>정상 target-strand 인식이나 PAM 판독으로 해석할 수 없다</b>. 고친 설계라면 TTN PAM을 displaced strand의 spacer-identical protospacer 5′에 두고 스페이서 상보 가닥을 target strand로 써야 한다.", "body"))
    st.append(figure_block(3, "fig3_guide_dna_interface.png",
                           "guide–DNA 인터페이스 — (A) sgRNA 뉴클레오타이드별 pLDDT, (B) 염기쌍 상태(스페이서–B 20/20·B–C 12/35 vs 셔플 35/35), (C) 단백질–핵산 접촉 잔기, (D–F) PAE 행렬(guide·noTpl·scrambled m0)"))

    st.extend(h2("3.5 촉매 자리 기하: R395/E423 거리와 셔플 대조군 주의 (그림 4A–B)"))
    st.append(P(
        "<b>가이드 · 템플릿 ON:</b> R395–DNA 4.59–7.97 Å(전부 chain C), E423–DNA 7.16–15.47 Å; R395–sgRNA 5.65–23.01 Å, E423–sgRNA 4.37–19.65 Å. "
        "<b>가이드 · 템플릿-프리:</b> R395–DNA <b>3.01–8.70 Å</b>(m2 3.01, m4 3.34, m0 4.16, m3 4.29, m1 8.70), E423–DNA <b>6.17–13.63 Å</b>(m0 6.17); R395–sgRNA 9.25–25.57 Å. "
        "<b>셔플:</b> R395–DNA 2.12–19.66 Å, E423–DNA 2.14–14.78 Å. <b>5개 중 4개 모델에서 DNA가 R395/E423에 물리적으로 스친다:</b> m0 R395–B 4.72 Å / E423–B 2.89 Å; m2 4.22/2.14 Å; m3 4.14/3.65 Å; m4 R395–C 2.12 Å(E423–C 8.14 Å); m1만 멀다(14.78 Å).", "body"))
    st.append(P(
        "<b>이 감사에서 가장 날카로운 주의점:</b> 가장 짧은 R395/E423–DNA 거리는 가이드 모델이 아니라 <b>셔플 대조군</b>에서 나온다. 셔플 대조군의 DNA(염기쌍 유지, pLDDT 30–32)가 GIY-YIG 도메인 표면에 우연히 닿아 있기 때문이다. "
        "접선 거리 통계만 쓰면 음성 대조에서 «촉매·표적 결합»을 검출하게 된다 — 사용하면 안 된다. 가이드 특이적 신호는 <b>조립 신뢰도 지표</b>(ipTM, chain-pair ipTM, PAE 최소, 체인 pLDDT)가 나르며, 이것이 가이드 10/10을 셔플 5/5와 분리한다(표 7). "
        "GIY-YIG 도메인의 sgRNA 접촉(<4 Å)은 가이드 0–21잔기 vs 셔플 0–2잔기(평균 9.4 vs 0.6)지만 이 접촉 수도 5/5를 분리하지 못한다(그림 3C). AF3는 화학 반응 좌표를 주지 않고 scissile phosphate나 금속 이온도 모델링하지 않았으므로 촉매 기하 주장은 하지 않는다.", "body"))

    st.extend(h2("3.6 fold와 구조 수렴 (그림 4C–D)"))
    st.append(P(
        "<b>GIY-YIG 도메인(372–462)은 15모델 모두에서 하나의 잘 정의된 fold</b>다: 모델 간 내부 Cα 거리행렬이 거의 동일(상관 0.98–0.99; 평균 절대차 ~0.5 Å), 작업 내 자기정렬 Cα RMSD 1.0–2.5 Å. "
        "Cα pLDDT는 <b>71.1–72.3</b>(guide), <b>72.0–73.1</b>(템플릿-프리; 템플릿 ON보다 소폭 높음), 69.2–71.0(셔플). core(1–371)는 가이드 작업에서 높다(84.3–84.6 / 83.4–84.0), 셔플에서는 낮다(73.6–74.5).", "body"))
    st.append(P(
        "<b>구조 수렴은 작업마다 다르다.</b> core(1–371) 쌍별 Cα RMSD는 guide 작업 내 <b>1.2 Å</b>(최대 1.6 Å), 템플릿-프리 작업 내 <b>5.05 Å</b>, 셔플 작업 내 <b>8.65 Å</b>이다. 템플릿-프리 평균은 이상치 하나 때문이다: "
        "<b>noTpl0/1/2/4 네 모델은 가이드 모델과 0.8–1.4 Å로 일치</b>하고, <b>noTpl3</b>만 다른 core 구조(9–11 Å)를 취한다. 셔플 작업에서는 scr1·scr3이 구별되고(6–12 Å) scr0/2/4는 가이드 모델에 더 가깝다(6–7 Å). "
        "core 적합 후 GIY-YIG 도메인 방향 RMSD 평균은 guide 4.1 Å, 템플릿-프리 6.4 Å, 셔플 13.6 Å이다.", "body"))
    st.append(figure_block(4, "fig4_active_site_and_fold.png",
                           "촉매 자리 기하와 fold — (A) R395/E423–DNA 거리(셔플도 2.1–4.7 Å 스침), (B) chain B vs C 거리, (C) 단백질 Cα pLDDT 프로파일, (D) core 1–371 쌍별 Cα RMSD 히트맵"))

    # ================= Ⅳ. 고찰 =================
    st.extend(h1("Ⅳ", "고찰"))
    st.append(P(
        "<b>남는 것.</b> 대표 융합의 핵심 서열 특징은 Table S1에서 독립적으로 재현된다: R395/E423을 가진 PF10544 양성 526-aa 서열 하나, 퇴화 RuvC(RuvC-I D225→S233; E324/D401 공백), zinc finger 소실, C-말단 GIY-YIG(PF10544) 372–462와 homolog R152/E177의 1:1 매핑. "
        "AF3는 Cas12f sgRNA 대리와 TTN dsDNA로 강한 <b>가이드 의존적·템플릿 독립적 조립</b>을 만든다: 전체 ipTM 0.64–0.68(가이드 10/10) vs 0.14(셔플 5/5), pair ipTM A–D 0.62–0.67 vs 0.11–0.14, PAE 최소 ~2–3 Å vs ~20–26 Å, "
        "가이드 특이적 20-bp protospacer 용해(스페이서 20/20; B–C 12/35)와 셔플에서의 35/35 이중가닥 유지. 템플릿-프리 작업이 이 모든 특징을 재현하므로 AF3 템플릿(7L48/7C7L Cas12f, 5IVA/2N8X LptE)의 산물이 아니다.", "body"))
    st.append(P(
        "<b>남지 않는 것.</b> (i) AF3는 절단을 측정하지 않는다. (ii) sgRNA는 융합 고유 가이드가 아니라 8J12 대리이며 pLDDT가 low-to-moderate(44–50; 스페이서 61–69)다. "
        "(iii) 입력 dsDNA가 TTN PAM을 스페이서 상보 가닥에 둔 8J12와 반대 배치여서 guide–chain B 쌍·chain C displacement를 정상 target-strand/PAM 인식으로 주장할 수 없다. "
        "(iv) R395/E423 원자 거리는 가이드 특이적이지 않다(셔플이 4/5에서 2.1–4.7 Å로 스침). (v) <code>has_clash = 0.0</code>과 sub-2 Å 단백질–sgRNA 접촉이 공존한다. "
        "(vi) 원문의 집단 통계(33 fusions·68 loci·identity/clade/Mantel·146-col CM·TTN 빈도·메타게놈 80 run)는 서열·목록이 비공개여서 <b>[미확인]</b>으로 남는다.", "body"))
    st.append(P(
        "<b>원문 대비 새 관찰.</b> (1) 대표 융합이 Table S1의 단일 accession(526 aa)로 특정된다(PF10544 양성·R395/E423·R152/E177 정합이 동시에 맞는 유일 서열). "
        "(2) «AsCas12f1 position 364»는 문헌 촉매 삼중주와 불일치하며 D364→T360으로 촉매 잔기가 아니다. "
        "(3) AFDB A0A6N7XIU3 템플릿 기록(1YD6, 4XLG)이 사례의 TM 0.50 GIY-YIG 비교를 템플릿 순환으로 만든다. "
        "(4) 템플릿-프리 대조를 포함한 AF3 3작업 시험이 견고한 가이드 특이적 조립 신호(10/10 vs 5/5)를 보이며, 동시에 셔플 대조군의 R395/E423 근접과 입력 dsDNA의 반대 PAM 극성이라는 주의점을 드러낸다.", "body"))
    st.append(P(
        "<b>열린 질문을 닫으려면.</b> (a) 고친 dsDNA 설계(PAM을 spacer-identical protospacer 5′에, 스페이서 상보 가닥을 target strand로)로 템플릿 ON/OFF AF3; (b) 원문 covariance model 또는 IMG/VR contig에서 융합 고유 guide RNA(repeat+scaffold) 확보; "
        "(c) GIY-YIG 활성부위 R395A/E423A 변이체와 cognate guide/PAM을 쓴 in vitro 절단.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계"))
    lims = [
        "<b>guide RNA는 대리.</b> 융합 고유 guide(146-column CM)는 비공개라 PDB 8J12 AsCas12f1 sgRNA(224 nt)를 썼고, sgRNA pLDDT 44.3–49.9(가이드/noTpl)는 low-to-moderate다(스페이서 61–69, 골격 43–48).",
        "<b>템플릿-프리 검증은 AF3의 템플릿 순환을 해소</b>하지만 AFDB homolog 모델 A0A6N7XIU3은 GIY-YIG 템플릿(1YD6, 4XLG) 기반으로 남는다; 원문의 1LN0 TM 0.50은 독립 근거가 아니다.",
        "<b>AF3는 절단 분석이 아니다.</b> 결과는 in silico 가이드 특이적 RNP–DNA 조립 신호이며 촉매 절단의 증거가 아니다.",
        "<b>dsDNA 설계의 가닥 극성이 8J12와 반대</b>(TTA를 chain B의 reverse-complement protospacer 5′에 배치); guide–chain B 쌍은 입력의 귀결이므로 PAM 판독·target-strand 선택을 입증하지 않는다.",
        "<b>원자 거리 지표는 진단적이지 않다</b>: 셔플 모델이 R395/E423에 2.12–4.72 Å로 스친다(m0/m2/m3/m4). 가이드 특이적 신호는 ipTM/PAE/pLDDT다.",
        "<b>작업당 seed 1개</b>; 작업 내 5모델은 독립 생물학적 반복이 아니며 5/5 순열확률 0.0040은 서술적이다.",
        "<b>집단·유전체 주장 미재현</b>(33 fusions, 68 loci, 50 groups, HHsearch 99.8 %/98.2 %, 활성부위 6잔기 33/33, 평균 39 %, clade 0.999, Mantel r 0.48, scaffold 55/68, TTN 13/14, 메타게놈 67/80, array/locus 통계) — 데이터 비공개.",
        "<b>대표 융합 귀속은 추론</b>(원문은 accession 미기재); 모든 기준을 만족하는 유일한 Table S1 서열이지 저자 확인은 아니다.",
        "<b>입체 근접</b>: 15모델 모두 <code>has_clash = 0.0</code>이나 단백질–sgRNA 최소 중원자 거리 0.56–1.61 Å가 존재; AF3 신뢰도는 물리적 결합에너지가 아니다.",
        "<b>scissile phosphate·금속 보조인자 모델 없음</b>: R395/E423 거리는 서술적이며 촉매 기하 주장을 하지 않는다.",
    ]
    for i, t in enumerate(lims, 1):
        st.append(P(f"{i}. {t}", "body"))

    # ================= Ⅵ. 데이터·코드 =================
    st.extend(h1("Ⅵ", "데이터·코드 재현"))
    st.append(P(
        "<b>로컬 패키지:</b> <code>publish/cas12f-giyyig-282-audit/</code>(단일 로컬 git 커밋; push·Release·DOI 없음). "
        "<b>결과:</b> <code>results/phase1_summary.json</code>, <code>results/af3_15model_table.json/.csv</code>, <code>results/af3_summary.json</code>, <code>results/verified_numbers.json</code>, <code>results/per_residue_plddt.json</code>, <code>results/structure_rmsd.json</code>. "
        "<b>원시 AF3 출력(mmCIF·full_data JSON·PAE·MSA)은 재배포하지 않는다</b>(AlphaFold Server Output Terms of Use, <code>terms_of_use.md</code>).", "body"))
    st.append(P(
        "<font name='NotoSansKR-Bold'>재현 순서(패키지 디렉터리에서):</font><br/>"
        "<code>python3 scripts/00_phase1_recompute.py</code>  →  <code>python3 scripts/01_analyze_af3_15models.py --af3-root ../../research/cas12f-giyyig-282</code>  →  "
        "<code>python3 scripts/02_make_fig1_benchmark.py</code>  →  <code>python3 scripts/03_make_fig2_phase1.py</code>  →  "
        "<code>python3 scripts/04_make_fig3_interface.py</code>  →  <code>python3 scripts/05_make_fig4_active_fold.py</code>  →  "
        "<code>python3 scripts/06_build_ko_pdf.py</code>", "note"))
    st.append(P(
        "<b>공개 출처:</b> 난제 페이지 <code>conjectures.claude.com/genome-gazing/282</code>; Table S1(PMC10910872, <code>NIHMS1969090-supplement-Table_S1.tsv</code>); UniProt A0A2U3D0N8·A0A6N7XIU3; AlphaFold DB AF-A0A6N7XIU3-F1 v6; RCSB PDB 8J12(entity 2/3/4)·1LN0; Pfam PF10544·PF01541·PF07282; AF3 템플릿 PDB 7L48·7C7L·5IVA·2N8X.", "body"))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "Anthropic. <i>Claude Conjectures — Conjecture #282: Cas12f-like phage proteins with a degenerate RuvC may cut DNA with a fused GIY-YIG domain.</i> Version 2, 17 December 2026, status conjecture/Open. <font color='#2C4360'>https://conjectures.claude.com/genome-gazing/282</font> (content_sha256 7f74eb36…3efe).",
        "Altae-Tran, H. et al. The widespread IS200/IS605 transposon family encodes diverse programmable RNA-guided endonucleases. <i>Science</i> <b>382</b>, 42–50 (2023). doi:10.1126/science.adi1910 (PMC10910872; Table S1 NIHMS1969090).",
        "Wu, T. et al. An engineered hypercompact CRISPR-Cas12f system with boosted gene-editing activity. <i>Nature Chemical Biology</i> <b>19</b>, 1384–1393 (2023). doi:10.1038/s41589-023-01380-9 (AsCas12f 구조; 촉매 D225/E324/D401; D364A 대조).",
        "Hino, T. et al. An AsCas12f-based compact genome-editing tool derived by deep mutational scanning and structural analysis. <i>Cell</i> <b>186</b>, 4920–4935 (2023). doi:10.1016/j.cell.2023.08.031 (PDB 8J12; AsCas12f1 422 aa; sgRNA 224 nt).",
        "UniProt Consortium. UniProtKB entries A0A2U3D0N8 (AsCas12f1) and A0A6N7XIU3 (<i>Tissierella pigra</i>). Accessed 2026-12-27.",
        "AlphaFold DB. AF-A0A6N7XIU3-F1-model_v6 (전체 pLDDT 84.88; 템플릿 1YWL/1YD6/1ZG2/4XLG). Accessed 2026-12-27.",
        "Pfam. PF10544 (T5orf172), PF01541 (GIY-YIG), PF07282 (OrfB_Zn_ribbon; Pfam 37.0). Accessed 2026-12-27.",
        "RCSB PDB. 8J12 (AsCas12f1–sgRNA–target DNA; Hino et al. 2023) and 1LN0 (I-TevI R27A catalytic domain). Accessed 2026-12-27.",
        "RCSB PDB templates returned by the AF3 search: 7L48 (Cas12f), 7C7L (Cas14a.1), 5IVA and 2N8X (LptE). Accessed 2026-12-28.",
        "Phase 1 audit record: <code>research/cas12f-giyyig-282/phase1-audit-2026-12-27.md</code> (2026-12-27 16:40 KST).",
    ]
    for i, r in enumerate(refs, 1):
        st.append(Paragraph(f"[{i}]  {r}", S["ref"]))
    st.append(Spacer(1, 8))

    # ================= 부록 A =================
    st.append(PageBreak())
    st.extend(h1("부록 A", "15모델 전체 표 (AF3 3작업 × 5모델)"))
    st.append(P(
        "모든 값은 원시 AF3 출력에서 재계산(<code>results/af3_15model_table.csv</code>). guide = 일치 가이드·템플릿 ON(seed 282001); notpl = 일치 가이드·템플릿-프리(seed 282004); scr = 셔플 가이드·템플릿 ON(seed 282002). "
        "체인 A = 융합 526 aa, B = DNA NTS 35 nt, C = DNA TS 35 nt, D = sgRNA 224 nt. pA–B/C/D = chain-pair ipTM; PAE A→D/B/C = <code>chain_pair_pae_min[0][3/1/2]</code>; "
        "prot Cα = 단백질 Cα pLDDT(1–526); GIY Cα = 372–462 Cα pLDDT; sgRNA·DNA = 원자 평균 pLDDT(D; B+C); R395–DNA·E423–DNA = 최소 중원자 거리(Å); sp–B = 스페이서–B 염기쌍(<4.5 Å, 20 중); B–C = B–C 염기쌍(35 중); GIY cont. = sgRNA에 접촉(<4 Å)하는 GIY-YIG 잔기 수.", "note"))
    rows = [
        ["job", "m", "ipTM", "pTM", "pA–B", "pA–C", "pA–D", "PAE A→D", "PAE A→B", "PAE A→C", "prot Cα", "GIY Cα", "sgRNA", "DNA", "R395–DNA", "E423–DNA", "sp–B", "B–C", "GIY cont."],
        ["guide", "0", "0.68", "0.66", "0.79", "0.57", "0.67", "1.94", "2.05", "2.40", "76.89", "71.42", "47.51", "59.70", "7.86", "7.16", "20", "12", "6"],
        ["guide", "1", "0.67", "0.66", "0.79", "0.56", "0.66", "1.87", "2.02", "2.40", "76.95", "71.12", "48.38", "59.00", "7.97", "13.62", "20", "12", "21"],
        ["guide", "2", "0.67", "0.66", "0.79", "0.57", "0.66", "2.22", "2.22", "2.52", "76.97", "72.29", "47.66", "58.06", "4.59", "11.41", "20", "12", "7"],
        ["guide", "3", "0.67", "0.65", "0.78", "0.59", "0.66", "2.02", "2.07", "2.27", "77.01", "71.45", "48.05", "60.53", "6.31", "13.03", "20", "12", "5"],
        ["guide", "4", "0.67", "0.67", "0.79", "0.59", "0.66", "1.90", "2.04", "2.27", "77.24", "72.12", "49.85", "59.93", "5.00", "15.47", "20", "12", "8"],
        ["notpl", "0", "0.67", "0.65", "0.76", "0.55", "0.66", "2.29", "2.46", "2.77", "76.77", "72.16", "46.05", "56.86", "4.16", "6.17", "20", "12", "8"],
        ["notpl", "1", "0.65", "0.64", "0.74", "0.55", "0.64", "2.61", "2.76", "3.23", "76.23", "72.03", "45.11", "57.52", "8.70", "11.54", "20", "12", "11"],
        ["notpl", "2", "0.65", "0.64", "0.77", "0.57", "0.63", "2.40", "2.40", "2.53", "76.65", "72.10", "44.34", "58.00", "3.01", "11.82", "20", "12", "1"],
        ["notpl", "3", "0.66", "0.66", "0.75", "0.54", "0.65", "2.14", "2.35", "3.00", "76.82", "72.62", "48.96", "54.94", "4.29", "13.63", "20", "12", "4"],
        ["notpl", "4", "0.64", "0.64", "0.73", "0.54", "0.62", "2.83", "2.96", "3.14", "76.56", "73.08", "45.07", "56.00", "3.34", "9.94", "20", "12", "12"],
        ["scr", "0", "0.14", "0.38", "0.15", "0.15", "0.11", "24.38", "20.77", "20.90", "70.05", "70.85", "25.21", "31.72", "4.72", "2.89", "0", "35", "0"],
        ["scr", "1", "0.14", "0.38", "0.11", "0.11", "0.14", "20.76", "26.39", "26.08", "69.92", "70.38", "25.77", "29.52", "19.66", "14.78", "0", "35", "0"],
        ["scr", "2", "0.14", "0.37", "0.16", "0.16", "0.11", "23.63", "19.89", "20.15", "70.06", "71.01", "26.68", "32.24", "4.22", "2.14", "0", "35", "0"],
        ["scr", "3", "0.14", "0.37", "0.15", "0.15", "0.14", "21.65", "20.85", "20.65", "69.11", "69.19", "25.37", "29.87", "4.14", "3.65", "0", "35", "2"],
        ["scr", "4", "0.14", "0.37", "0.10", "0.10", "0.14", "21.87", "24.60", "25.29", "69.62", "69.96", "25.55", "29.74", "2.12", "8.14", "0", "35", "1"],
    ]
    st.append(table_block("A1", "AF3 15모델 전체 표 (원시 출력에서 재계산)",
                          make_table(rows, [27, 12, 19, 19, 21, 21, 21, 26, 26, 26, 24, 24, 24, 24, 28, 28, 17, 17, 24],
                                     font_size=5.9, leading=8.0, pad_lr=1.7)))
    st.append(P(
        "모든 모델 <code>has_clash = 0.0</code>; <code>fraction_disordered</code> guide 0.05–0.07, notpl 0.03–0.08, scr 0.11–0.13. "
        "그림 4C의 잔기별 pLDDT와 그림 3D–F의 PAE는 원시 AF3 출력에서 직접 읽었다.", "note"))

    # ================= 부록 B =================
    st.extend(h1("부록 B", "주장별 판정"))
    t_verdict = [
        ["주장 [1]", "이 패키지가 시험한 것", "결과", "판정"],
        ["대표 융합은 Cas12f형 단백질 + C-말단 GIY-YIG 융합", "Table S1 127,994 → 47 R395/E423 → PF10544; HMM", "유일 히트 <code>IMG_3300015360&amp;&amp;0163144_10299037&amp;&amp;10_1591_-1</code>(526 aa; PF10544 372–462, 16.9, 3.9×10<super>−7</super>)", "<b>지지</b>(귀속 추론)"],
        ["RuvC-I Asp·zinc finger·RuvC-III 소실", "AsCas12f1 BLOSUM45 매핑; PF07282 HMM", "D225→S233; E324/D401 공백; Zn Cys 1/4; PF07282 무신호", "<b>지지</b>(대표)"],
        ["GIY-YIG 활성부위 R/E ↔ I-TevI R27/E75; homolog R152/E177", "정렬 매핑", "R152→R395, E177→E423 정확", "<b>지지</b>"],
        ["GIY-YIG fold가 1LN0과 독립(TM 0.50)", "AFDB v6 템플릿 기록", "템플릿 1YWL·1YD6·1ZG2·4XLG(1YD6/4XLG = GIY-YIG)", "<b>템플릿 순환</b>"],
        ["«AsCas12f1 position 364» 촉매 치환", "문헌 삼중주 + 정렬", "D364→T360; D364A 활성(Wu 2023)", "<b>원문 불일치</b>"],
        ["33 fusions·68 loci·22/25·74/77·33/33·39 %·clade·Mantel·CM 55/68·TTN 13/14·67/80", "공개 데이터 미공개", "재현 불가", "<b>[미확인]</b>"],
        ["융합이 Cas12f sgRNA + TTN dsDNA를 가이드 특이적으로 결합", "AF3 3작업×5모델(guide ON·guide 템플릿-프리·scr ON)", "guide 0.67–0.68 / noTpl 0.64–0.67 vs scr 0.14 ipTM(10/10 vs 5/5); PAE 1.9–3.2 vs 20–26 Å; 스페이서–B 20/20 vs scr 35/35 이중가닥", "<b>지지</b>(in silico 조립, 대리 sgRNA)"],
        ["AF3 모델의 템플릿 순환", "템플릿-프리 작업 282004", "템플릿 없음; 지표 동일(평균 ipTM −0.018)", "<b>AF3에 대해 해소</b>"],
        ["guide가 target strand와 쌍을 이루고 PAM을 읽는다", "8J12 entity 서열 vs 입력 설계", "입력 PAM–protospacer 극성이 8J12와 반대; 스페이서가 chain B(PAM 보유)와 쌍", "<b>미입증</b>"],
        ["R395/E423 기하가 촉매를 시사", "15모델 DNA 거리", "셔플 4/5이 2.12–4.72 Å로 스침; 가이드 거리가 더 짧지 않음", "<b>거리만으로 불가</b>"],
        ["촉매적 DNA 절단", "— (미시험)", "in vitro 미검증", "<b>미검증</b>"],
        ["선행 독립 감사", "Zenodo·GitHub·Europe PMC·OpenAlex·Crossref·웹(2026-12-27)", "0팀(X 미검색)", "<b>0팀</b>(우선권 주장 아님)"],
    ]
    st.append(table_block("B1", "주장별 판정 요약", make_table(t_verdict, [92, 88, 235, 88], font_size=6.3, leading=8.6)))

    # ================= 부록 C =================
    st.extend(h1("부록 C", "용어"))
    gloss = [
        ["용어", "정의"],
        ["체인 귀속", "A = 융합 단백질 526 aa · B = DNA 35 nt(입력 «NTS»; 설계 5′-TTA 보유, 스페이서 상보) · C = DNA 35 nt(입력 «TS»; 스페이서 same-sense) · D = sgRNA 224 nt — 출력 mmCIF 서열·토큰 수로 15/15 검증."],
        ["chain-pair ipTM", "AF3 체인 쌍 인터페이스 신뢰도(<code>chain_pair_iptm[i][j]</code>); A–D가 단백질–sgRNA."],
        ["chain_pair_pae_min", "두 체인 사이 최소 예측 정렬 오차(Å); «행 i → 열 j» 표기."],
        ["core / GIY-YIG / tail", "단백질 영역 1–371(Cas12f형 core) · 372–462(PF10544 포락선, 91 aa) · 463–526(C-말단 꼬리; pLDDT ~40–44, 무질서)."],
        ["PF10544 / PF01541 / PF07282", "Pfam T5orf172(여기서 발견된 GIY-YIG 관련 도메인) · GIY-YIG(무신호) · OrfB_Zn_ribbon(zinc ribbon, 무신호; InterPro 2026-10-06 폐기)."],
        ["8J12 sgRNA 대리", "융합 고유의 146-column CM guide가 비공개이므로 구조적 대리로 쓴 PDB 8J12 AsCas12f1 sgRNA 224 nt(Hino 등 2023)."],
        ["스페이서–B 쌍", "sgRNA nt 205–224와 chain B nt 4–23 사이 염기 원자 접촉(<4.5 Å) 수(반평행)."],
        ["B–C 이중가닥 상태", "B_i vs C_{36−i} 염기 원자 접촉(<4.5 Å) 수(35쌍: protospacer 20 + flank 12)."],
        ["템플릿-프리 작업", "seed 282004, <code>useStructureTemplate:false</code>; <code>templates/</code> 디렉터리 없음; mmCIF 5개 모두 <code>_ma_template</code> 0줄."],
        ["[확인] / [미확인]", "이 감사에서 재계산·확인 / 데이터 비공개·미검색으로 재현하지 못함."],
    ]
    st.append(make_table(gloss, [92, 411], font_size=6.4, leading=8.7))

    st.append(Spacer(1, 6))
    st.append(P(
        f"<b>문서 최종 업데이트: {UPDATE_TS}.</b> 본 보고서의 모든 수치는 2026-12-27(KST) 공개 데이터 응답과 AlphaFold Server 실측 3건"
        "(융합 526 aa+8J12 sgRNA 224 nt+TTN dsDNA 35 bp, seed 282001 템플릿 ON; 동일 서열 seed 282004 템플릿-프리; 셔플 가이드 seed 282002 템플릿 ON; 각 5모델=15모델)에 한정된다. "
        "습식 실험 검증 전 단계의 계산 프리프린트(로컬 패키지, 미투고 · DOI pending)이며, 모든 수치는 <code>scripts/01_analyze_af3_15models.py</code>로 재계산 가능하다. "
        "AF3 Server 출력은 AlphaFold Server Output Terms of Use 적용을 받는다. 의료·임상 조언이 아니다.", "note"))

    return st


def main():
    story = build_story()
    doc = PaperDoc(OUT_PDF)
    doc.multiBuild(story)
    if os.path.exists(OUT_PDF):
        shutil.copyfile(OUT_PDF, PKG_PDF)
    try:
        import fitz
        d = fitz.open(OUT_PDF)
        n = d.page_count
        d.close()
    except Exception:
        n = -1
    print("built", OUT_PDF, os.path.getsize(OUT_PDF), "pages", n, "updated", UPDATE_TS)
    print("copied", PKG_PDF, os.path.getsize(PKG_PDF) if os.path.exists(PKG_PDF) else "-")


if __name__ == "__main__":
    main()
