<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
<p align="center"><img src=".github/brand-mark.svg" width="72" alt="Thompson Axiomata"></p>

# Licensing Metadata Kit

<p align="center"><b>by <a href="https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit">Brent Alexander Thompson</a> · <a href="https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit">Thompson Axiomata LLC</a></b><br><a href="https://thompsonaxiomata.com/services?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit">Services</a> · <a href="https://thompsonaxiomata.com/offerings/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit">Offerings</a> · <a href="https://learn.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit">Learn</a> · <a href="https://demo.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit">Demos</a> · <a href="https://thompsonaxiomata.com/contact?service=Data+Licensing&utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit">Book a call</a></p>

**Give every dataset a machine-readable licence and lineage card, and catch conflicts before a deal or an audit does.**

<p align="center"><img src="docs/how-it-works.png" width="860" alt="Sample lineage: a non-commercial source inside a commercial product is flagged"></p>

## Why it matters

Before you sell, share or train on data you need to know where it came from and what its licences allow. One non-commercial source buried in a commercial product can stall a sale or trigger a takedown. This kit records licence and provenance as open-standard metadata and checks the whole lineage automatically.

- **Dataset cards** in JSON-LD using W3C vocabularies: [DCAT](https://www.w3.org/TR/vocab-dcat-3/) (catalogue), [ODRL](https://www.w3.org/TR/odrl-model/) (permissions and prohibitions), [PROV](https://www.w3.org/TR/prov-o/) (derived-from lineage).
- **Licences** referenced by [SPDX](https://spdx.org/licenses/) URL.
- **Checker** that flags missing metadata, provenance gaps and licence conflicts.

## How it works

<p align="center"><img src="docs/demo-output.png" width="860" alt="lmk output: 3 cards pass, sales-forecast fails"></p>

The checker loads every `*.jsonld` card in a folder, follows `prov:wasDerivedFrom` links, and compares each card's licence and ODRL policy with its sources. Standard library only: no dependencies beyond Python 3.11+.

> **Thompson Axiomata LLC** builds this kind of system for clients. Licensing data in or out, or preparing datasets for AI training? Get the provenance and license review done before the deal or the audit. [Talk to Brent Alexander Thompson](https://thompsonaxiomata.com/contact?service=Data+Licensing&utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit).

## Quickstart (60 seconds)

```bash
uv sync
uv run lmk cards/
uv run lmk cards/ --mermaid   # lineage diagram
uv run pytest
```

## A card

```json
{
  "@id": "https://data.example.com/datasets/regional-index",
  "@type": "dcat:Dataset",
  "dct:title": "Regional demand index",
  "dct:publisher": "Example Analytics Co.",
  "dct:license": "https://spdx.org/licenses/CC-BY-4.0",
  "dct:bibliographicCitation": "County census extract, State Statistics Office (CC BY 4.0)",
  "prov:wasDerivedFrom": ["https://data.example.com/datasets/county-census"],
  "odrl:hasPolicy": {
    "@type": "odrl:Offer",
    "odrl:permission": [{"odrl:action": "odrl:use"}, {"odrl:action": "odrl:commercialize"}]
  }
}
```

Full examples are in [`cards/`](cards/).

## Lineage figure

`lmk cards/ --mermaid` prints the provenance graph as Mermaid, which GitHub renders. Cards with problems are red. Paste it into a PR, wiki or data catalog page:

```mermaid
flowchart LR
  d0["County census extract<br/>CC-BY-4.0"]
  d1["Regional demand index<br/>CC-BY-4.0"]
  d0 --> d1
  d2["Retail sales forecast<br/>CC-BY-4.0"]
  class d2 fail
  d0 --> d2
  d3 --> d2
  d3["Station weather research set<br/>CC-BY-NC-4.0"]
  classDef fail fill:#fde8e8,stroke:#c0392b
```

## Rules checked

| Rule | Example finding |
|---|---|
| Required fields | `missing dct:publisher` |
| Known licence | `license 'MyLicense' is not a recognised SPDX data license` |
| Non-commercial sources | `permits commercialize but source … is CC-BY-NC-4.0` |
| Share-alike sources | `source … is share-alike (ODbL-1.0); this card must use ODbL-1.0` |
| Attribution | `source … requires attribution: add dct:bibliographicCitation` |
| Provenance gaps | `source … has no card (provenance gap)` |

The exit code is 1 when any card has a problem, so it works as a CI gate. The licence table lives in `src/lmk/check.py` and is easy to extend.

## Project layout

| Path | Purpose |
|---|---|
| `src/lmk/check.py` | Card loading, licence table, compatibility rules |
| `src/lmk/__main__.py` | Command-line interface |
| `cards/` | Four sample dataset cards |
| `tests/` | pytest suite |

## Scope and next steps

A starting point for a data licensing programme, not legal advice. Client engagements add contract-specific licences, catalog integration, and review workflows for incoming and outgoing data.

## Design notes

Diagrams of the rules and data flow are in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Work with Thompson Axiomata

Licensing data in or out, or preparing datasets for AI training? Get the provenance and license review done before the deal or the audit.

- [Data Licensing and Bespoke Data Governance](https://thompsonaxiomata.com/offerings/data-governance/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)
- [Secure data exchange](https://thompsonaxiomata.com/secure-exchange?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)
- [Security and trust](https://thompsonaxiomata.com/trust/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)
- [Standards we build on](https://thompsonaxiomata.com/standards?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)
- [All offerings](https://thompsonaxiomata.com/offerings/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)
- [Learn hub (free lessons)](https://learn.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)
- **[Start a conversation with Brent →](https://thompsonaxiomata.com/contact?service=Data+Licensing&utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)**

---

Created and maintained by **Brent Alexander Thompson**, expert ontologist and founder of **[Thompson Axiomata LLC](https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)**: data governance, ontology and AI consulting. [Contact](https://thompsonaxiomata.com/contact?service=Data+Licensing&utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit) · [About](https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit) · [Newsroom](https://thompsonaxiomata.com/newsroom/?utm_source=github&utm_medium=readme&utm_campaign=licensing-metadata-kit)

MIT licensed. © 2026 Thompson Axiomata LLC — Brent Alexander Thompson.
<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
