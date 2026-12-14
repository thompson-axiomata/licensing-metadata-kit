# Thompson Axiomata LLC — Brent Alexander Thompson
"""Check DCAT + ODRL dataset cards for missing metadata and license conflicts.

A card is a JSON-LD file describing one dataset: who publishes it, its license
(an SPDX URL), the datasets it was derived from (prov:wasDerivedFrom), and an
ODRL policy saying what users may and may not do.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

SPDX = "https://spdx.org/licenses/"
# SPDX id -> (commercial use allowed, share-alike required, attribution required)
LICENSES = {
    "CC0-1.0": (True, False, False),
    "PDDL-1.0": (True, False, False),
    "CC-BY-4.0": (True, False, True),
    "CDLA-Permissive-2.0": (True, False, False),
    "CC-BY-SA-4.0": (True, True, True),
    "ODbL-1.0": (True, True, True),
    "CDLA-Sharing-1.0": (True, True, False),
    "CC-BY-NC-4.0": (False, False, True),
    "CC-BY-NC-SA-4.0": (False, True, True),
}
REQUIRED = ["dct:title", "dct:publisher", "dct:license", "odrl:hasPolicy"]


@dataclass
class Result:
    id: str
    license: str
    problems: list[str] = field(default_factory=list)


def license_id(card: dict) -> str:
    return str(card.get("dct:license", "")).removeprefix(SPDX)


def actions(card: dict, kind: str) -> set[str]:
    rules = card.get("odrl:hasPolicy", {}).get(f"odrl:{kind}", [])
    return {r.get("odrl:action", "").removeprefix("odrl:") for r in rules}


def load_cards(folder: Path) -> dict[str, dict]:
    cards = {}
    for p in sorted(folder.glob("*.jsonld")):
        card = json.loads(p.read_text(encoding="utf-8"))
        cards[card["@id"]] = card
    return cards


def check_card(card: dict, cards: dict[str, dict]) -> Result:
    lic = license_id(card)
    res = Result(card.get("@id", "?"), lic or "none")
    res.problems += [f"missing {k}" for k in REQUIRED if not card.get(k)]
    if lic and lic not in LICENSES:
        res.problems.append(f"license '{lic}' is not a recognised SPDX data license")
    commercial = "commercialize" in actions(card, "permission")
    if commercial and lic in LICENSES and not LICENSES[lic][0]:
        res.problems.append(f"policy permits commercialize but own license {lic} is non-commercial")

    for src_id in card.get("prov:wasDerivedFrom", []):
        src = cards.get(src_id)
        if src is None:
            res.problems.append(f"source {src_id} has no card (provenance gap)")
            continue
        s_lic = license_id(src)
        if s_lic not in LICENSES:
            continue
        s_commercial, s_share_alike, s_attr = LICENSES[s_lic]
        if commercial and not s_commercial:
            res.problems.append(f"permits commercialize but source {src_id} is {s_lic}")
        if s_share_alike and lic != s_lic:
            res.problems.append(f"source {src_id} is share-alike ({s_lic}); this card must use {s_lic}")
        if s_attr and not card.get("dct:bibliographicCitation"):
            res.problems.append(f"source {src_id} ({s_lic}) requires attribution: add dct:bibliographicCitation")
    return res


def check_folder(folder: Path) -> list[Result]:
    cards = load_cards(folder)
    return [check_card(c, cards) for c in cards.values()]


def to_mermaid(folder: Path) -> str:
    """Lineage figure: one node per card (red when it has problems), arrows source -> derived.

    GitHub renders the output when pasted into a ```mermaid block.
    """
    cards = load_cards(folder)
    ids = {cid: f"d{i}" for i, cid in enumerate(cards)}
    lines = ["flowchart LR"]
    for cid, card in cards.items():
        res = check_card(card, cards)
        title = card.get("dct:title", cid)
        lines.append(f'  {ids[cid]}["{title}<br/>{res.license}"]')
        if res.problems:
            lines.append(f"  class {ids[cid]} fail")
        for src in card.get("prov:wasDerivedFrom", []):
            if src not in ids:
                ids[src] = f"d{len(ids)}"
                name = src.rsplit("/", 1)[-1]
                lines += [f'  {ids[src]}["{name}<br/>no card"]', f"  class {ids[src]} fail"]
            lines.append(f"  {ids[src]} --> {ids[cid]}")
    lines.append("  classDef fail fill:#fde8e8,stroke:#c0392b")
    return "\n".join(lines) + "\n"
# Thompson Axiomata LLC — Brent Alexander Thompson
