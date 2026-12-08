#!/usr/bin/env python3
"""
Converte qualquer CSV exportado do Google Maps (Outscraper, Instant Data Scraper,
Apify, ou o modelo deste repositório) em um JSON limpo e classificado pronto
para importar no Painel de Prospecção.

Uso:
    python scripts/converter_leads.py seus_leads.csv --cidade "Campinas - SP" -o leads_prontos.json
"""

import argparse
import csv
import hashlib
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import quote_plus

SOCIAL_RE = re.compile(
    r"instagram\.com|facebook\.com|fb\.com|linktr\.ee|wa\.me|whatsapp|bio\.link|beacons\.ai|ifood\.com|anota\.ai|goomer\.app",
    re.I,
)


def norm_key(s: str) -> str:
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.lower().strip()


def norm_phone_br(raw: str) -> str:
    d = re.sub(r"\D", "", raw or "").lstrip("0")
    if len(d) in (10, 11):
        d = "55" + d
    return d if 12 <= len(d) <= 13 else ""


def classify_site(url: str, explicit: str = "") -> str:
    if explicit:
        low = explicit.lower()
        if "sem site" in low:
            return "Sem site"
        if any(k in low for k in ("rede", "insta", "link")):
            return "Só rede social / link"
        if "tem site" in low:
            return "Tem site"
    u = (url or "").strip().lower()
    if not u:
        return "Sem site"
    if SOCIAL_RE.search(u):
        return "Só rede social / link"
    return "Tem site"


def classify_priority(sit: str, aval: int, wa: str, explicit: str = "") -> str:
    if explicit:
        m = re.match(r"^\s*([ABCD])", explicit.upper())
        if m:
            return m.group(1)
    if not wa:
        return "D"
    if sit == "Tem site":
        return "C"
    if aval >= 30:
        return "A"
    if aval >= 5:
        return "B"
    return "D"


def pick(row_norm: dict, *keys: str) -> str:
    for k in keys:
        v = row_norm.get(k, "")
        if v and str(v).strip():
            return str(v).strip()
    return ""


def convert(csv_path: Path, cidade: str) -> list[dict]:
    raw_text = csv_path.read_text(encoding="utf-8-sig", errors="replace")
    first = raw_text.splitlines()[0] if raw_text.splitlines() else ""
    delim = ";" if first.count(";") > first.count(",") else ("\t" if first.count("\t") > 2 else ",")

    reader = csv.DictReader(raw_text.splitlines(), delimiter=delim)
    leads = []
    seen = set()

    for idx, row in enumerate(reader, 1):
        rn = {norm_key(k): (v or "").strip() for k, v in row.items() if k}
        empresa = pick(rn, "empresa", "nome", "name", "title", "business", "razao social")
        if not empresa:
            continue
        cat = pick(rn, "categoria (maps)", "categoria", "category", "subtypes", "type")
        nicho = pick(rn, "nicho", "niche", "segmento") or cat or "Geral"
        tel = pick(rn, "telefone", "phone", "whatsapp", "celular", "fone")
        wa = norm_phone_br(pick(rn, "whatsapp_num", "w") or tel)
        url = pick(rn, "site / link atual", "site", "website", "url", "link")
        sit = classify_site(url, pick(rn, "situacao do site", "situacao", "status site"))
        aval_str = re.sub(r"\D", "", pick(rn, "avaliacoes", "reviews", "review_count", "user_ratings_total"))
        aval = int(aval_str) if aval_str else 0
        nota = pick(rn, "nota", "rating", "score").replace(",", ".")
        end = pick(rn, "endereco", "address", "full_address", "rua")
        maps = pick(rn, "google maps", "maps", "place_url", "google_maps_url")
        if not maps:
            maps = f"https://www.google.com/maps/search/?api=1&query={quote_plus(f'{empresa} {cidade}'.strip())}"
        prio = classify_priority(sit, aval, wa, pick(rn, "prioridade", "priority", "p"))

        sig = hashlib.sha1(f"{empresa.lower()}|{wa or end.lower()}".encode("utf-8")).hexdigest()[:12]
        lead_id = pick(rn, "id", "place_id") or f"lead_{sig}"
        if lead_id in seen:
            continue
        seen.add(lead_id)

        leads.append({
            "id": lead_id,
            "p": prio,
            "n": nicho,
            "e": empresa,
            "c": cat or nicho,
            "r": nota,
            "a": aval,
            "s": sit,
            "u": url,
            "t": tel or wa,
            "w": wa,
            "d": end,
            "m": maps,
        })
    return leads


def main():
    parser = argparse.ArgumentParser(description="Converte CSV de leads para JSON do Painel de Prospecção.")
    parser.add_argument("input_csv", type=Path, help="Caminho do arquivo CSV com leads")
    parser.add_argument("--cidade", default="", help='Cidade/UF para links do Google Maps (ex.: "Campinas - SP")')
    parser.add_argument("-o", "--output", type=Path, default=Path("leads_prontos.json"), help="Arquivo JSON de saída")
    args = parser.parse_args()

    leads = convert(args.input_csv, args.cidade)
    args.output.write_text(json.dumps(leads, ensure_ascii=False, indent=2), encoding="utf-8")

    counts = {p: sum(1 for l in leads if l["p"] == p) for p in ("A", "B", "C", "D")}
    print(f"OK! {len(leads)} leads salvos em {args.output}")
    print(f"Prioridades -> A (Quente): {counts['A']} | B (Morno): {counts['B']} | C (Upgrade): {counts['C']} | D (Frio): {counts['D']}")


if __name__ == "__main__":
    main()
