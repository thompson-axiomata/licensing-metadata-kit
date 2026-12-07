# Thompson Axiomata LLC — Brent Alexander Thompson
"""License compatibility rules against the sample cards."""
import json
from pathlib import Path

from lmk.__main__ import main
from lmk.check import check_folder

CARDS = Path(__file__).resolve().parent.parent / "cards"
B = "https://data.example.com/datasets/"


def results():
    return {r.id.removeprefix(B): r for r in check_folder(CARDS)}


def test_clean_cards_pass():
    r = results()
    assert r["county-census"].problems == []
    assert r["weather-research"].problems == []
    assert r["regional-index"].problems == []


def test_forecast_conflicts():
    probs = results()["sales-forecast"].problems
    assert any("weather-research is CC-BY-NC-4.0" in p for p in probs)
    assert any("requires attribution" in p for p in probs)


def test_share_alike_and_missing_fields(tmp_path):
    (tmp_path / "osm.jsonld").write_text(json.dumps({
        "@id": "osm", "dct:title": "Roads", "dct:publisher": "OSM",
        "dct:license": "https://spdx.org/licenses/ODbL-1.0", "odrl:hasPolicy": {}}))
    (tmp_path / "d.jsonld").write_text(json.dumps({
        "@id": "d", "dct:license": "https://spdx.org/licenses/CC0-1.0",
        "prov:wasDerivedFrom": ["osm", "ghost"]}))
    probs = {r.id: r.problems for r in check_folder(tmp_path)}["d"]
    assert "missing dct:title" in probs
    assert any("share-alike" in p for p in probs)
    assert any("ghost has no card" in p for p in probs)


def test_cli_exit_code():
    assert main([str(CARDS)]) == 1
# Thompson Axiomata LLC — Brent Alexander Thompson
