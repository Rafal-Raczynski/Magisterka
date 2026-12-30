# -*- coding: utf-8 -*-
"""Wstawia rozdzialy 1-4 (pliki .md w folderach Rozdzial_N\\tekst) do pracy w Wordzie.

Zachowuje poczatek pracy (strona tytulowa, streszczenie, oswiadczenia, spis tresci),
bibliografie oraz style dokumentu (Nagwek1-3, Legenda, Akapitzlist). Podpisy rysunkow i tabel
sa polami SEQ, a spisy rysunkow i tabel polami TOC, wiec Word odswieza je po otwarciu.
Cytowania: istniejace pozycje [1]-[17] jako pola Zotero, pozostale jako zolte znaczniki [CYT: ...]
z komentarzem zawierajacym pelny opis zrodla.

Uruchomienie:  .venv\\Scripts\\python.exe Praca\\generator\\zbuduj_prace.py
Wymaga tymczasowo pakietow python-docx, lxml, pillow, pypandoc_binary.
Numery stron w spisach uzupelnia Word: skrypt odswiez_pola.ps1 (otwiera plik w tle, odswieza pola
i zapisuje) lub reczne Ctrl+A, F9 po otwarciu pliku.
"""
import copy
import json
import random
import re
import shutil
import string
import sys
import tempfile
import zipfile
from pathlib import Path

import pypandoc
from docx import Document
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.text.paragraph import Paragraph
from docx.text.run import Run
from lxml import etree
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
random.seed(11)

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "Praca" / "praca_pI_WE_PW_2026_Rafal_Raczynski.docx"
OUT = ROOT / "Praca" / "praca_pI_WE_PW_2026_Rafal_Raczynski_rozdz1-4.docx"

XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

CH = ROOT
CHAPTERS = [
    dict(num=1, title=None, off=0, files=[CH / "Rozdzial_1/tekst/Rozdzial_1_poprawiony.md"]),
    dict(num=2, title=None, off=0, files=[CH / "Rozdzial_2/tekst/Rozdzial_2_poprawiony.md"]),
    dict(num=3, title="Koncepcja rozwoju pojazdów elektrycznych w Polsce", off=1,
         files=[CH / "Rozdzial_3/tekst/Rozdzial_3.md"]),
    dict(num=4, title="Opracowanie modelu prognostycznego dotyczące liczby pojazdów EV w Polsce, "
                      "uwzględniając kryteria techniczne i ekonomiczne", off=1,
         files=[CH / f"Rozdzial_4/tekst/Rozdzial_4_{k}.md" for k in range(1, 9)]),
]

# ---------------------------------------------------------------- etykiety cytowan
N_LABELS = {
    1: "Sierzchula i in. 2014", 2: "Coffman i in. 2017", 3: "Li i in. 2017", 4: "Springel 2021",
    5: "PSNM, Barometr Nowej Mobilności 2026", 6: "PSNM, Barometr 2024", 7: "KE/EAFO, Consumer Monitor 2025",
    8: "PSNM 15.10.2025", 9: "PSNM, Rok 2025", 10: "IEA, Global EV Outlook 2026", 11: "BloombergNEF 12.2025",
    13: "EPBD 2024/1275, art. 14", 14: "Uchwała RM nr 149/2025", 15: "PSNM 19.05.2025",
    16: "Euro 7, rozp. 2024/1257", 18: "Autocar, BMW REx", 19: "LFP vs NMC (ScienceDirect 2024)",
    20: "SAE J3400 (NACS)",
}
# (etykieta, numer pozycji Zotero lub None)
FN_INFO = {
    "Rozdzial_3": {
        1: ("Rada UE, cel 2040 (5.03.2026)", None), 2: ("rozp. 2019/631 zm. 2023/851", None),
        3: ("KE, Automotive package 16.12.2025", None), 4: ("PE, stanowisko XII 2026", None),
        5: ("Rada UE, brak stanowiska 21.12.2026", None), 6: ("COM(2025) 994, floty firmowe", None),
        7: ("AFIR, rozp. 2023/1804", 5), 8: ("KPEiK, przyjęty 8.06.2026", None),
        9: ("KPEiK, Zał. 3 i tekst główny", None), 10: ("Uchwała RM nr 149/2025", None),
        11: ("Plan Rozwoju Elektromobilności 2016", None), 12: ("PSNM 15.10.2025, Polish EV Outlook 2025", None),
        13: ("MKiŚ, NaszEauto 12.11.2025", None), 14: ("NFOŚiGW, NaszEauto", None),
        15: ("NaszEauto, brak kolejnej edycji", None), 16: ("MKiŚ, Fundusz Modernizacyjny", None),
        17: ("przepisy CIT/PIT, limit 225 tys. zł", None),
    },
    "Rozdzial_4_2": {
        1: ("EAFO, nowe rejestracje", 11), 2: ("Eurostat nama_10_pc, PKB", 13),
        3: ("EAFO, punkty ładowania", 11), 4: ("Eurostat tps00001, ludność", None),
        5: ("Eurostat nrg_pc_204, ceny prądu", 14), 6: ("Weekly Oil Bulletin", 15),
        7: ("GUS, flota samochodów", 16), 8: ("EAFO, flota EV", 11), 9: ("ustawa z 7.07.2023", 17),
    },
    "Rozdzial_4_5": {10: ("rozp. 2019/631 zm. 2023/851", None)},
    "Rozdzial_4_7": {
        11: ("KOBiZE, NID 2025", None),
        12: ("KPEiK Zał. 3 tab. 2.19; Weiss i in. 2024", None),
        13: ("Sears i in. 2014; Apostolaki-Iosifidou i in. 2017", None),
        14: ("Eurostat, nrg_bal_c (energia w transporcie drogowym)", None),
    },
}

# ---------------------------------------------------------------- narzedzia XML
_bm_id = [3000]
_pic_id = [9000]
COMMENTS = []          # (element w:r, tekst komentarza)
STATS = {"zotero": 0, "markery": 0, "ref": 0, "rownania": 0, "rysunki": 0, "tabele": 0, "ostrzezenia": []}


def next_bm():
    _bm_id[0] += 1
    return str(_bm_id[0])


def set_space(t):
    t.set(XML_SPACE, "preserve")


def rpr(fmt=frozenset(), size=None, font=None, color=None, hl=False, noproof=False):
    r = OxmlElement("w:rPr")
    if font:
        f = OxmlElement("w:rFonts")
        for a in ("w:ascii", "w:hAnsi", "w:cs"):
            f.set(qn(a), font)
        r.append(f)
    if "b" in fmt:
        r.append(OxmlElement("w:b"))
        r.append(OxmlElement("w:bCs"))
    if "i" in fmt:
        r.append(OxmlElement("w:i"))
        r.append(OxmlElement("w:iCs"))
    if noproof:
        r.append(OxmlElement("w:noProof"))
    if color:
        c = OxmlElement("w:color")
        c.set(qn("w:val"), color)
        r.append(c)
    if size:
        for tag in ("w:sz", "w:szCs"):
            s = OxmlElement(tag)
            s.set(qn("w:val"), str(size))
            r.append(s)
    if hl:
        h = OxmlElement("w:highlight")
        h.set(qn("w:val"), "yellow")
        r.append(h)
    if "sup" in fmt or "sub" in fmt:
        v = OxmlElement("w:vertAlign")
        v.set(qn("w:val"), "superscript" if "sup" in fmt else "subscript")
        r.append(v)
    return r if len(r) else None


def mk_run(text, **kw):
    r = OxmlElement("w:r")
    rp = rpr(**kw)
    if rp is not None:
        r.append(rp)
    t = OxmlElement("w:t")
    set_space(t)
    t.text = text
    r.append(t)
    return r


def fld_runs(instr, result, **kw):
    def fc(kind):
        r = OxmlElement("w:r")
        rp = rpr(**kw)
        if rp is not None:
            r.append(rp)
        f = OxmlElement("w:fldChar")
        f.set(qn("w:fldCharType"), kind)
        r.append(f)
        return r

    ri = OxmlElement("w:r")
    it = OxmlElement("w:instrText")
    set_space(it)
    it.text = instr
    ri.append(it)
    return [fc("begin"), ri, fc("separate"), mk_run(result, **kw), fc("end")]


def fld_simple(instr, result):
    f = OxmlElement("w:fldSimple")
    f.set(qn("w:instr"), instr)
    r = OxmlElement("w:r")
    rp = OxmlElement("w:rPr")
    rp.append(OxmlElement("w:noProof"))
    r.append(rp)
    t = OxmlElement("w:t")
    t.text = result
    r.append(t)
    f.append(r)
    return f


def bm_start(name, bid):
    b = OxmlElement("w:bookmarkStart")
    b.set(qn("w:id"), bid)
    b.set(qn("w:name"), name)
    return b


def bm_end(bid):
    b = OxmlElement("w:bookmarkEnd")
    b.set(qn("w:id"), bid)
    return b


def para(style=None, keep_next=False, numid=None, jc=None, first_line=None, left=None, spacing=None,
         tabs=None):
    p = OxmlElement("w:p")
    ppr = OxmlElement("w:pPr")
    if style:
        s = OxmlElement("w:pStyle")
        s.set(qn("w:val"), style)
        ppr.append(s)
    if keep_next:
        ppr.append(OxmlElement("w:keepNext"))
    if numid is not None:
        n = OxmlElement("w:numPr")
        il = OxmlElement("w:ilvl")
        il.set(qn("w:val"), "0")
        ni = OxmlElement("w:numId")
        ni.set(qn("w:val"), str(numid))
        n.append(il)
        n.append(ni)
        ppr.append(n)
    if tabs:
        tb = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "right")
        tab.set(qn("w:leader"), "dot")
        tab.set(qn("w:pos"), str(tabs))
        tb.append(tab)
        ppr.append(tb)
    if spacing:
        sp = OxmlElement("w:spacing")
        for k, v in spacing.items():
            sp.set(qn("w:" + k), str(v))
        ppr.append(sp)
    if first_line is not None or left is not None:
        ind = OxmlElement("w:ind")
        if left is not None:
            ind.set(qn("w:left"), str(left))
        if first_line is not None:
            ind.set(qn("w:firstLine"), str(first_line))
        ppr.append(ind)
    if jc:
        j = OxmlElement("w:jc")
        j.set(qn("w:val"), jc)
        ppr.append(j)
    if len(ppr):
        p.append(ppr)
    return p


# ---------------------------------------------------------------- przygotowanie md
FN_DEF = re.compile(r"^\[\^(\d+)\]:\s*(.*)$", re.M)
FN_RANGE = re.compile(
    r"(na podstawie |uzasadnienie w )przypis(?:ów|ach)\s+((?:\d+(?:–\d+)?)(?:,\s*\d+(?:–\d+)?)*)")


def expand_footnote_ranges(txt):
    """'na podstawie przypisów 1–7' -> kolejne znaczniki przypisów (po zamianie na cytowania)."""
    def rep(m):
        nums = []
        for part in re.split(r",\s*", m.group(2)):
            if "–" in part:
                a, b = part.split("–")
                nums += list(range(int(a), int(b) + 1))
            else:
                nums.append(int(part))
        lead = "uzasadnienie: " if m.group(1).startswith("uzasadnienie") else m.group(1)
        return lead + "".join("⟦FN%d⟧" % n for n in nums)
    return FN_RANGE.sub(rep, txt)


def preprocess(path):
    txt = path.read_text(encoding="utf-8-sig")
    n_sources = {}
    if path.stem == "Rozdzial_2_poprawiony":
        cut = txt.find("## Źródła do dopisania do bibliografii")
        tail = txt[cut:]
        txt = txt[:cut]
        for m in re.finditer(r"^\[N(\d+)\]\s+(.*)$", tail, re.M):
            n_sources[int(m.group(1))] = m.group(2).strip()
    txt = txt.replace("> //grafika", "")
    defs = {int(k): v.strip() for k, v in FN_DEF.findall(txt)}
    txt = FN_DEF.sub("", txt)
    txt = expand_footnote_ranges(txt)
    txt = re.sub(r"\[\^(\d+)\]", lambda m: "⟦FN%s⟧" % m.group(1), txt)
    m = re.search(r"^---\s*$", txt, re.M)
    if m and path.stem == "Rozdzial_4_2":
        txt = txt[: m.start()]
    return txt, defs, n_sources


def md_to_ast(txt):
    return json.loads(pypandoc.convert_text(txt, "json", format="markdown"))["blocks"]


# ---------------------------------------------------------------- AST -> elementy posrednie
LABEL_RE = re.compile(r"^(Rys\.|Rysunek|Tabela)$")
NUM_RE = re.compile(r"^(\d+\.\d+)\.?$")


def plain(inls):
    out = []
    for i in inls:
        t = i["t"]
        c = i.get("c")
        if t == "Str":
            out.append(c)
        elif t in ("Space", "SoftBreak", "LineBreak"):
            out.append(" ")
        elif t in ("Emph", "Strong", "Underline", "SmallCaps", "Superscript", "Subscript"):
            out.append(plain(c))
        elif t in ("Span", "Link"):
            out.append(plain(c[1]))
        elif t == "Quoted":
            out.append("„" + plain(c[1]) + "”")
        elif t in ("Code", "Math"):
            out.append(c[1])
    return "".join(out)


def strip_label(inl):
    """Zdejmuje poczatkowe 'Rys. 2.1.' / 'Tabela 3.2.' z podpisu; zwraca (numer, reszta)."""
    inl = list(inl)
    num = None
    if inl and inl[0]["t"] in ("Emph", "Strong"):
        first = inl[0]
        txt = plain(first["c"]).strip()
        m = re.match(r"^(Rys\.|Rysunek|Tabela)\s+(\d+\.\d+)", txt)
        if m:
            num = m.group(2)
            inl = inl[1:] if first["t"] == "Strong" else list(first["c"]) + inl[1:]
    if inl and inl[0]["t"] == "Str" and LABEL_RE.match(inl[0]["c"]):
        k = 1
        while k < len(inl) and inl[k]["t"] in ("Space", "SoftBreak"):
            k += 1
        if k < len(inl) and inl[k]["t"] == "Str" and NUM_RE.match(inl[k]["c"]):
            num = NUM_RE.match(inl[k]["c"]).group(1)
            k += 1
            inl = inl[k:]
    while inl and inl[0]["t"] in ("Space", "SoftBreak"):
        inl = inl[1:]
    return num, inl


def is_caption_para(inl, label):
    return bool(inl) and inl[0]["t"] in ("Strong", "Emph") and re.match(
        r"^%s\s+\d+\.\d+" % label, plain(inl[0]["c"]).strip())


def collect(blocks, items, ctx):
    i = 0
    while i < len(blocks):
        b = blocks[i]
        t = b["t"]
        c = b.get("c")
        if t == "Header":
            level = c[0]
            text = plain(c[2])
            text = re.sub(r"^\d+(\.\d+)*\.?\s+", "", text)
            items.append(("h", level, text))
        elif t in ("Para", "Plain"):
            inl = c
            text0 = plain(inl)
            if text0.strip() == "//grafika":
                i += 1
                continue
            if is_caption_para(inl, "Tabela") and i + 1 < len(blocks) and blocks[i + 1]["t"] == "Table":
                num, cap = strip_label(inl)
                items.append(("tbl", blocks[i + 1]["c"], cap, num))
                i += 2
                continue
            if len(inl) == 1 and inl[0]["t"] == "Image":
                i = handle_image(blocks, i, inl[0]["c"], inl[0]["c"][1], items, ctx)
                continue
            if len(inl) == 1 and inl[0]["t"] == "Math" and inl[0]["c"][0]["t"] == "DisplayMath":
                items.append(("eq", inl[0]["c"][1]))
                i += 1
                continue
            small = bool(items) and items[-1][0] == "tbl" and re.match(
                r"^(Źródło|Oznaczenia|Zmienna objaśniana)", text0)
            if small:
                items.append(("note", inl))
            else:
                items.append(("p", inl, text0.startswith("[WKLEJ")))
        elif t == "Figure":
            attr, cap, fblocks = c
            img = None
            for fb in fblocks:
                for x in fb.get("c", []):
                    if isinstance(x, dict) and x.get("t") == "Image":
                        img = x["c"]
            alt = cap[1][0]["c"] if cap and cap[1] else (img[1] if img else [])
            i = handle_image(blocks, i, img, alt, items, ctx)
            continue
        elif t == "Table":
            capblocks = c[1][1]
            cap_inl = capblocks[0]["c"] if capblocks else []
            num, cap = strip_label(cap_inl)
            items.append(("tbl", c, cap, num))
        elif t == "BulletList":
            for it in c:
                for blk in it:
                    if blk["t"] in ("Plain", "Para"):
                        items.append(("li", blk["c"]))
        elif t == "OrderedList":
            for it in c[1]:
                for blk in it:
                    if blk["t"] in ("Plain", "Para"):
                        items.append(("li", blk["c"]))
        elif t == "BlockQuote":
            collect(c, items, ctx)
        elif t == "HorizontalRule":
            pass
        i += 1


def handle_image(blocks, i, img, alt, items, ctx):
    path = (ctx["dir"] / img[2][0]).resolve()
    nxt = blocks[i + 1] if i + 1 < len(blocks) else None
    num = None
    if nxt and nxt["t"] == "Para" and is_caption_para(nxt["c"], r"(?:Rys\.|Rysunek)"):
        num, cap = strip_label(nxt["c"])
        consumed = 2
    else:
        num, cap = strip_label(alt)
        consumed = 1
    items.append(("fig", path, cap, num))
    return i + consumed


# ---------------------------------------------------------------- spłaszczanie inline
def flatten(inls, fmt=frozenset()):
    out = []
    for i in inls:
        t = i["t"]
        c = i.get("c")
        if t == "Str":
            out.append(("t", c, fmt))
        elif t in ("Space", "SoftBreak"):
            out.append(("t", " ", fmt))
        elif t == "LineBreak":
            out.append(("br",))
        elif t == "Emph":
            out += flatten(c, fmt | {"i"})
        elif t == "Strong":
            out += flatten(c, fmt | {"b"})
        elif t == "Superscript":
            out += flatten(c, fmt | {"sup"})
        elif t == "Subscript":
            out += flatten(c, fmt | {"sub"})
        elif t in ("Underline", "SmallCaps"):
            out += flatten(c, fmt)
        elif t in ("Span", "Link"):
            out += flatten(c[1], fmt)
        elif t == "Quoted":
            out.append(("t", "„", fmt))
            out += flatten(c[1], fmt)
            out.append(("t", "”", fmt))
        elif t == "Code":
            out.append(("t", c[1], fmt))
        elif t == "Math":
            out.append(("m", c[1], c[0]["t"] == "DisplayMath", fmt))
    merged = []
    for it in out:
        if it[0] == "t" and merged and merged[-1][0] == "t" and merged[-1][2] == it[2]:
            merged[-1] = ("t", merged[-1][1] + it[1], it[2])
        else:
            merged.append(it)
    return merged


# ---------------------------------------------------------------- równania (OMML przez pandoc)
_omml_cache = {}


def omml(tex, display):
    key = (tex, display)
    if key in _omml_cache:
        return copy.deepcopy(_omml_cache[key])
    src = ("$$%s$$" if display else "$%s$") % tex
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "m.docx"
        pypandoc.convert_text(src, "docx", format="markdown", outputfile=str(out))
        xml = zipfile.ZipFile(out).read("word/document.xml")
    root = etree.fromstring(xml)
    tag = "{%s}oMathPara" % M_NS if display else "{%s}oMath" % M_NS
    found = root.find(".//" + tag)
    if found is None:
        found = root.find(".//{%s}oMath" % M_NS)
    if found is None:
        raise ValueError("Brak OMML dla: " + tex)
    _omml_cache[key] = found
    STATS["rownania"] += 1
    return copy.deepcopy(found)


# ---------------------------------------------------------------- cytowania
ZOT = {}          # numer -> instrText (szablon z pracy)


def collect_zotero(doc):
    body = doc.element.body
    for p in body.iter(qn("w:p")):
        cur = None
        for r in p.iter(qn("w:r")):
            fc = r.find(qn("w:fldChar"))
            if fc is not None:
                tp = fc.get(qn("w:fldCharType"))
                if tp == "begin":
                    cur = {"instr": "", "res": "", "state": "i"}
                elif tp == "separate" and cur:
                    cur["state"] = "r"
                elif tp == "end" and cur:
                    if "ZOTERO_ITEM" in cur["instr"]:
                        n = re.match(r"^\[(\d+)\]$", cur["res"].strip())
                        if n and int(n.group(1)) not in ZOT:
                            ZOT[int(n.group(1))] = cur["instr"]
                    cur = None
                continue
            if cur:
                it = r.find(qn("w:instrText"))
                if it is not None:
                    cur["instr"] += it.text or ""
                elif cur["state"] == "r":
                    for t in r.iter(qn("w:t")):
                        cur["res"] += t.text or ""


def zotero_runs(n, **kw):
    new_id = "".join(random.choices(string.ascii_letters + string.digits, k=8))
    instr = re.sub(r'"citationID":"[^"]+"', '"citationID":"%s"' % new_id, ZOT[n], count=1)
    STATS["zotero"] += 1
    return fld_runs(instr, "[%d]" % n, **kw)


def marker(label, comment, **kw):
    kw = dict(kw)
    kw["hl"] = True
    r = mk_run("[CYT: %s]" % label, **kw)
    COMMENTS.append((r, comment))
    STATS["markery"] += 1
    return r


TOKEN = re.compile(
    r"⟦FN(\d+)⟧|\[(N\d+|\d{1,2})\]|"
    r"\b(Rys\.|Rysunek|Rysunku|rysunek|rysunku|rysunkiem|Tabela|tabela|tabeli|Tabeli|tabelę|tabelach|tabelami)"
    r"(\s+)(\d+\.\d+)(?!\.\d|\d)"
)
REGISTRY = {"fig": set(), "tab": set()}


def bm_name(kind, num):
    return "_Ref%s%s" % ("Rys" if kind == "fig" else "Tab", num.replace(".", "_"))


def text_elements(text, ctx, fmt=frozenset(), **kw):
    els = []
    pos = 0
    for m in TOKEN.finditer(text):
        if m.start() > pos:
            els.append(mk_run(text[pos:m.start()], fmt=fmt, **kw))
        if m.group(1):                                   # przypis -> cytowanie
            k = int(m.group(1))
            label, zot = FN_INFO[ctx["key"]][k]
            if zot is not None and zot in ZOT:
                els += zotero_runs(zot, fmt=fmt, **kw)
            else:
                els.append(marker(label, ctx["defs"].get(k, label), fmt=fmt, **kw))
        elif m.group(2):                                 # [n] lub [N#]
            tok = m.group(2)
            if tok.startswith("N"):
                k = int(tok[1:])
                label = N_LABELS.get(k, tok)
                full = ctx["n_sources"].get(k) or ctx["all_n"].get(k, label)
                els.append(marker("%s: %s" % (tok, label), "%s – %s" % (tok, full), fmt=fmt, **kw))
            else:
                k = int(tok)
                if k in ZOT:
                    els += zotero_runs(k, fmt=fmt, **kw)
                else:
                    els.append(marker(tok, "Pozycja [%d] z bibliografii" % k, fmt=fmt, **kw))
        else:                                            # odwolanie do rysunku / tabeli
            label, sp, num = m.group(3), m.group(4), m.group(5)
            kind = "fig" if label[0] in "Rr" else "tab"
            if num in REGISTRY[kind]:
                els.append(mk_run(label + sp, fmt=fmt, **kw))
                els += fld_runs(" REF %s \\h " % bm_name(kind, num), num, fmt=fmt, **kw)
                STATS["ref"] += 1
            else:
                els.append(mk_run(label + sp + num, fmt=fmt, **kw))
                STATS["ostrzezenia"].append("Odwołanie do nieistniejącego %s %s" % (kind, num))
        pos = m.end()
    if pos < len(text):
        els.append(mk_run(text[pos:], fmt=fmt, **kw))
    return els


def render_inlines(inls, ctx, base_fmt=frozenset(), **kw):
    els = []
    for it in flatten(inls, base_fmt):
        if it[0] == "t":
            els += text_elements(it[1], ctx, it[2], **kw)
        elif it[0] == "m":
            els.append(omml(it[1], False))
        elif it[0] == "br":
            r = OxmlElement("w:r")
            r.append(OxmlElement("w:br"))
            els.append(r)
    return els


def plain_for_toc(inls):
    s = plain(inls)
    s = re.sub(r"⟦FN\d+⟧", "", s)
    return s.strip()


# ---------------------------------------------------------------- obrazy
def picture_paragraph(doc, path):
    rid, _ = doc.part.get_or_add_image(str(path))
    with Image.open(path) as im:
        w, h = im.size
    name = path.name
    if name.startswith("Rys_2_1_"):
        width_cm = 8.2
    elif name.startswith("Rys_4_1_"):
        width_cm = 5.0
    else:
        width_cm = 16.0
    cx = int(width_cm * 360000)
    cy = int(cx * h / w)
    max_cy = int(11.5 * 360000)
    if cy > max_cy:
        cx = int(cx * max_cy / cy)
        cy = max_cy
    _pic_id[0] += 1
    pid = _pic_id[0]
    xml = (
        '<w:r %s><w:rPr><w:noProof/></w:rPr><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
        '<wp:extent cx="%d" cy="%d"/><wp:docPr id="%d" name="Obraz %d" descr="%s"/>'
        '<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
        '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        '<pic:pic><pic:nvPicPr><pic:cNvPr id="0" name="%s"/><pic:cNvPicPr/></pic:nvPicPr>'
        '<pic:blipFill><a:blip r:embed="%s"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        '<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="%d" cy="%d"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>'
        '</wp:inline></w:drawing></w:r>'
        % (nsdecls("w", "wp", "a", "pic", "r"), cx, cy, pid, pid, name, name, rid, cx, cy)
    )
    p = para(keep_next=True, jc="center")
    p.append(parse_xml(xml))
    return p


# ---------------------------------------------------------------- podpisy
CAPS = []   # (rodzaj, numer, bookmark _Toc, tekst do spisu)


def caption_paragraph(kind, chap, n, cap_inl, ctx):
    num = "%d.%d" % (chap, n)
    label = "Rys. " if kind == "fig" else "Tabela "
    seq = "Rys._" if kind == "fig" else "Tabela"
    toc_name = "_Toc9%03d%04d" % (chap, (0 if kind == "fig" else 500) + n)
    p = para(style="Legenda", jc="center" if kind == "fig" else None)
    b_toc, b_ref = next_bm(), next_bm()
    p.append(bm_start(toc_name, b_toc))
    p.append(mk_run(label))
    p.append(bm_start(bm_name(kind, num), b_ref))     # zakladka obejmuje tylko numer (np. 2.1)
    p.append(fld_simple(" STYLEREF 1 \\s ", str(chap)))
    p.append(mk_run("."))
    p.append(fld_simple(" SEQ %s \\* ARABIC \\s 1 " % seq, str(n)))
    p.append(bm_end(b_ref))
    p.append(mk_run(" "))
    for e in render_inlines(cap_inl, ctx):
        p.append(e)
    p.append(bm_end(b_toc))
    CAPS.append((kind, num, toc_name, label + num + " " + plain_for_toc(cap_inl)))
    return p


# ---------------------------------------------------------------- tabele
ALIGN = {"AlignLeft": "left", "AlignRight": "right", "AlignCenter": "center", "AlignDefault": "left"}


def build_table(tbl, ctx):
    attr, caption, colspecs, thead, tbodies, tfoot = tbl
    aligns = [ALIGN.get(cs[0]["t"], "left") for cs in colspecs]
    rows = []
    for r in thead[1]:
        rows.append((True, [cell for cell in r[1]]))
    for tb in tbodies:
        for r in tb[2] + tb[3]:
            rows.append((False, [cell for cell in r[1]]))
    ncol = len(colspecs)
    lens = [4] * ncol
    for hdr, cells in rows:
        for j, cell in enumerate(cells[:ncol]):
            txt = " ".join(plain(b["c"]) for b in cell[4] if b["t"] in ("Plain", "Para"))
            longest = max([len(w) for w in txt.split()] + [0])
            lens[j] = max(lens[j], min(len(txt), 34), min(longest, 20))
    total = 9071
    weights = [max(x, 6) for x in lens]
    widths = [int(total * w / sum(weights)) for w in weights]
    widths[-1] += total - sum(widths)
    size = None if ncol <= 4 else (20 if ncol == 5 else 18)
    font = "Aptos Narrow"

    t = OxmlElement("w:tbl")
    tp = OxmlElement("w:tblPr")
    tw = OxmlElement("w:tblW")
    tw.set(qn("w:w"), str(total))
    tw.set(qn("w:type"), "dxa")
    tp.append(tw)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tp.append(lay)
    mar = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement("w:" + side)
        e.set(qn("w:w"), "70")
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tp.append(mar)
    look = OxmlElement("w:tblLook")
    look.set(qn("w:val"), "04A0")
    for k, v in (("firstRow", "1"), ("lastRow", "0"), ("firstColumn", "1"), ("lastColumn", "0"),
                 ("noHBand", "0"), ("noVBand", "1")):
        look.set(qn("w:" + k), v)
    tp.append(look)
    t.append(tp)
    grid = OxmlElement("w:tblGrid")
    for w_ in widths:
        g = OxmlElement("w:gridCol")
        g.set(qn("w:w"), str(w_))
        grid.append(g)
    t.append(grid)

    body_idx = 0
    for ri, (hdr, cells) in enumerate(rows):
        tr = OxmlElement("w:tr")
        trp = OxmlElement("w:trPr")
        trp.append(OxmlElement("w:cantSplit"))
        if hdr:
            trp.append(OxmlElement("w:tblHeader"))
        tr.append(trp)
        fill = "156082" if hdr else ("C0E6F5" if body_idx % 2 == 0 else None)
        if not hdr:
            body_idx += 1
        for j, cell in enumerate(cells[:ncol]):
            tc = OxmlElement("w:tc")
            tcp = OxmlElement("w:tcPr")
            tcw = OxmlElement("w:tcW")
            tcw.set(qn("w:w"), str(widths[j]))
            tcw.set(qn("w:type"), "dxa")
            tcp.append(tcw)
            bd = OxmlElement("w:tcBorders")
            for side in ("top", "left", "bottom", "right"):
                e = OxmlElement("w:" + side)
                e.set(qn("w:val"), "single")
                e.set(qn("w:sz"), "4")
                e.set(qn("w:space"), "0")
                e.set(qn("w:color"), "auto")
                bd.append(e)
            tcp.append(bd)
            if fill:
                sh = OxmlElement("w:shd")
                sh.set(qn("w:val"), "clear")
                sh.set(qn("w:color"), fill)
                sh.set(qn("w:fill"), fill)
                tcp.append(sh)
            va = OxmlElement("w:vAlign")
            va.set(qn("w:val"), "center")
            tcp.append(va)
            tc.append(tcp)
            blocks = [b for b in cell[4] if b["t"] in ("Plain", "Para")] or [{"t": "Plain", "c": []}]
            for blk in blocks:
                p = para(jc=aligns[j], first_line=0, spacing={"line": 240, "lineRule": "auto"})
                kw = dict(font=font, size=size, color="FFFFFF" if hdr else "000000")
                for e in render_inlines(blk["c"], ctx, frozenset({"b"}) if hdr else frozenset(), **kw):
                    p.append(e)
                tc.append(p)
            tr.append(tc)
        t.append(tr)
    STATS["tabele"] += 1
    return t


# ---------------------------------------------------------------- skladanie rozdzialow
def split_on_br(inls):
    parts, cur = [], []
    for i in inls:
        if i["t"] == "LineBreak":
            parts.append(cur)
            cur = []
        else:
            cur.append(i)
    parts.append(cur)
    return [p for p in parts if p]


def build_chapter_elements(doc, chap, ctx_list):
    """ctx_list: lista (items, ctx) dla kolejnych plikow rozdzialu."""
    els = []
    fig_n = tab_n = 0
    for items, ctx in ctx_list:
        for it in items:
            kind = it[0]
            if kind == "h":
                level = it[1] + chap["off"]
                style = "Nagwek%d" % min(level, 3)
                p = para(style=style)
                p.append(mk_run(it[2]))
                els.append(p)
            elif kind == "p":
                parts = split_on_br(it[1])
                for k, part in enumerate(parts):
                    if len(parts) > 1:
                        p = para(first_line=0, left=0 if k == 0 else 284)
                    else:
                        p = para()
                    for e in render_inlines(part, ctx, hl=it[2]):
                        p.append(e)
                    els.append(p)
            elif kind == "li":
                p = para(style="Akapitzlist", numid=8)
                for e in render_inlines(it[1], ctx):
                    p.append(e)
                els.append(p)
            elif kind == "note":
                p = para(first_line=0, spacing={"before": 60, "after": 120})
                for e in render_inlines(it[1], ctx, size=18):
                    p.append(e)
                els.append(p)
            elif kind == "eq":
                p = para(first_line=0)
                p.append(omml(it[1], True))
                els.append(p)
            elif kind == "fig":
                fig_n += 1
                if it[3] and it[3] != "%d.%d" % (chap["num"], fig_n):
                    STATS["ostrzezenia"].append("Numer rysunku w tekście %s != %d.%d" % (it[3], chap["num"], fig_n))
                els.append(picture_paragraph(doc, it[1]))
                els.append(caption_paragraph("fig", chap["num"], fig_n, it[2], ctx))
                STATS["rysunki"] += 1
            elif kind == "tbl":
                tab_n += 1
                if it[3] and it[3] != "%d.%d" % (chap["num"], tab_n):
                    STATS["ostrzezenia"].append("Numer tabeli w tekście %s != %d.%d" % (it[3], chap["num"], tab_n))
                els.append(caption_paragraph("tab", chap["num"], tab_n, it[2], ctx))
                els.append(build_table(it[1], ctx))
                els.append(para())
    return els


def list_block(doc, kind, heading_text, label_re):
    """Buduje spis rysunkow lub tabel (pole TOC \\c) wypelniony biezacymi podpisami."""
    out = []
    h = para(style="Nagwek1")
    npr = OxmlElement("w:numPr")
    il = OxmlElement("w:ilvl")
    il.set(qn("w:val"), "0")
    ni = OxmlElement("w:numId")
    ni.set(qn("w:val"), "0")
    npr.append(il)
    npr.append(ni)
    h.find(qn("w:pPr")).append(npr)
    h.append(mk_run(heading_text))
    out.append(h)
    entries = [c for c in CAPS if c[0] == kind]
    ident = "Rys. " if kind == "fig" else "Tabela"
    for idx, (k, num, toc, text) in enumerate(entries):
        p = para(style="Spisilustracji", tabs=9061)
        if idx == 0:
            for r in fld_runs(' TOC \\h \\z \\c "%s" ' % ident, "")[:3]:
                p.append(r)
        hl = OxmlElement("w:hyperlink")
        hl.set(qn("w:anchor"), toc)
        hl.set(qn("w:history"), "1")
        r1 = OxmlElement("w:r")
        rp = OxmlElement("w:rPr")
        rs = OxmlElement("w:rStyle")
        rs.set(qn("w:val"), "Hipercze")
        rp.append(rs)
        rp.append(OxmlElement("w:noProof"))
        r1.append(rp)
        t = OxmlElement("w:t")
        set_space(t)
        t.text = text
        r1.append(t)
        hl.append(r1)
        r2 = OxmlElement("w:r")
        rp2 = OxmlElement("w:rPr")
        rp2.append(OxmlElement("w:noProof"))
        rp2.append(OxmlElement("w:webHidden"))
        r2.append(rp2)
        r2.append(OxmlElement("w:tab"))
        hl.append(r2)
        for r in fld_runs(" PAGEREF %s \\h " % toc, "0", noproof=True):
            hl.append(r)
        p.append(hl)
        out.append(p)
    endp = OxmlElement("w:p")
    r = OxmlElement("w:r")
    f = OxmlElement("w:fldChar")
    f.set(qn("w:fldCharType"), "end")
    r.append(f)
    endp.append(r)
    out.append(endp)
    return out


def main():
    tmp = Path(tempfile.mkdtemp()) / "src.docx"
    shutil.copyfile(SRC, tmp)
    doc = Document(str(tmp))
    body = doc.element.body
    kids = list(body.iterchildren())

    def text_of(el):
        return "".join(t.text or "" for t in el.iter(qn("w:t")))

    idx_wstep = next(i for i, k in enumerate(kids)
                     if k.tag == qn("w:p") and text_of(k) == "Wstęp" and
                     k.find(qn("w:pPr")) is not None and
                     k.find(qn("w:pPr")).find(qn("w:pStyle")) is not None)
    idx_biblio = next(i for i, k in enumerate(kids)
                      if k.tag == qn("w:p") and text_of(k) == "Bibliografia")
    idx_sect_before_biblio = idx_biblio - 1
    assert kids[idx_sect_before_biblio].find(qn("w:pPr")).find(qn("w:sectPr")) is not None
    idx_spis_r = next(i for i, k in enumerate(kids) if k.tag == qn("w:p") and text_of(k) == "Spis rysunków")
    # kontynuacja pierwszego pola TOC: koniec spisu tabel = pierwszy pusty akapit z fldChar end po 'Spis tabel'
    idx_spis_t = next(i for i, k in enumerate(kids) if k.tag == qn("w:p") and "Spis tabel" in text_of(k)
                      and i > idx_spis_r)
    idx_end = next(i for i in range(idx_spis_t, len(kids))
                   if kids[i].tag == qn("w:p") and kids[i].find(".//" + qn("w:fldChar")) is not None
                   and text_of(kids[i]) == "" and i > idx_spis_t + 1)
    # element 'sekcji ciaglej' miedzy rozdz. 2 i 3 (zachowany z oryginalu)
    sect_mid = next(copy.deepcopy(kids[i]) for i in range(idx_wstep, idx_biblio)
                    if kids[i].tag == qn("w:p") and kids[i].find(qn("w:pPr")) is not None
                    and kids[i].find(qn("w:pPr")).find(qn("w:sectPr")) is not None)
    collect_zotero(doc)
    print("Szablony Zotero:", sorted(ZOT))

    # --- wczytanie rozdzialow
    all_n = {}
    parsed = []
    for chap in CHAPTERS:
        ctx_list = []
        for f in chap["files"]:
            txt, defs, n_src = preprocess(f)
            all_n.update(n_src)
            blocks = md_to_ast(txt)
            items = []
            ctx = {"dir": f.parent, "key": f.stem, "defs": defs, "n_sources": n_src, "all_n": all_n}
            collect(blocks, items, ctx)
            ctx_list.append((items, ctx))
        parsed.append((chap, ctx_list))
    # --- rejestr podpisow (przed renderowaniem, bo odwolania moga wyprzedzac podpisy)
    for chap, ctx_list in parsed:
        fn = tn = 0
        for items, ctx in ctx_list:
            for it in items:
                if it[0] == "fig":
                    fn += 1
                    REGISTRY["fig"].add("%d.%d" % (chap["num"], fn))
                elif it[0] == "tbl":
                    tn += 1
                    REGISTRY["tab"].add("%d.%d" % (chap["num"], tn))
    # --- zbudowanie elementow
    new_els = []
    for ci, (chap, ctx_list) in enumerate(parsed):
        for ctx in [c for _, c in ctx_list]:
            ctx["all_n"] = all_n
        if chap["title"]:
            if chap["num"] == 3:
                new_els.append(copy.deepcopy(sect_mid))
            h = para(style="Nagwek1")
            h.append(mk_run(chap["title"]))
            new_els.append(h)
        new_els += build_chapter_elements(doc, chap, ctx_list)

    # --- wymiana tresci: od 'Wstep' do akapitu sekcji przed Bibliografia
    anchor = kids[idx_sect_before_biblio]
    for el in kids[idx_wstep:idx_sect_before_biblio]:
        body.remove(el)
    for el in new_els:
        anchor.addprevious(el)
    # --- spisy rysunkow i tabel
    first_spis = kids[idx_spis_r]
    block = list_block(doc, "fig", "Spis rysunków", None) + list_block(doc, "tab", "Spis tabel", None)
    for el in kids[idx_spis_r:idx_end + 1]:
        body.remove(el)
    last_tail = kids[idx_end + 1] if idx_end + 1 < len(kids) else None
    for el in block:
        if last_tail is not None:
            last_tail.addprevious(el)
        else:
            body.append(el)

    # --- komentarze do znacznikow cytowan
    body_obj = doc._body
    for r, text in COMMENTS:
        par = Paragraph(r.getparent(), body_obj)
        doc.add_comment(Run(r, par), text=text, author="Copilot", initials="AI")

    # --- Word ma odswiezyc pola (spis tresci, spisy rysunkow i tabel, SEQ, REF)
    st = doc.settings.element
    uf = st.find(qn("w:updateFields"))
    if uf is None:
        uf = OxmlElement("w:updateFields")
        before = None
        for tag in ("w:hdrShapeDefaults", "w:footnotePr", "w:endnotePr", "w:compat"):
            before = st.find(qn(tag))
            if before is not None:
                break
        if before is not None:
            before.addprevious(uf)
        else:
            st.append(uf)
    uf.set(qn("w:val"), "true")

    doc.save(str(OUT))
    print("Zapisano:", OUT)
    print({k: v for k, v in STATS.items() if k != "ostrzezenia"})
    for w in STATS["ostrzezenia"]:
        print("UWAGA:", w)


if __name__ == "__main__":
    main()
