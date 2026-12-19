<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
# How cards are checked

Each `*.jsonld` file in the folder is one dataset card (DCAT for the description, ODRL for the policy, PROV for lineage). `lmk` loads all cards first, so it can follow `prov:wasDerivedFrom` links between them.

## Card model

```mermaid
classDiagram
  class Dataset {
    @id
    dct:title
    dct:publisher
    dct:license (SPDX)
    dct:bibliographicCitation
  }
  class Policy {
    odrl:permission[]
    odrl:prohibition[]
  }
  Dataset --> Policy : hasPolicy (ODRL)
  Dataset --> Dataset : wasDerivedFrom (PROV)
```

## Checks per card

```mermaid
flowchart TD
  C["card"] --> R{"title, publisher,<br>license, policy present?"}
  R --> K{"license is a known<br>SPDX data license?"}
  K --> O{"permits commercialize<br>but own license is NC?"}
  O --> S["for each source card"]
  S --> S1{"source has a card?"}
  S1 -- no --> GAP["provenance gap"]
  S1 -- yes --> S2{"source NC but<br>this card commercial?"}
  S2 --> S3{"source share-alike:<br>same license here?"}
  S3 --> S4{"source needs attribution:<br>citation present?"}
```

Any "no" on a required check becomes a problem line in the report; a card with no problems passes.

## License table

| SPDX id | Commercial | Share-alike | Attribution |
|---|:-:|:-:|:-:|
| CC0-1.0, PDDL-1.0, CDLA-Permissive-2.0 | ✓ | | |
| CC-BY-4.0 | ✓ | | ✓ |
| CC-BY-SA-4.0, ODbL-1.0 | ✓ | ✓ | ✓ |
| CDLA-Sharing-1.0 | ✓ | ✓ | |
| CC-BY-NC-4.0 | | | ✓ |
| CC-BY-NC-SA-4.0 | | ✓ | ✓ |

---

Written by **Brent Alexander Thompson**, expert ontologist and founder of **[Thompson Axiomata LLC](https://thompsonaxiomata.com/about?utm_source=github&utm_medium=docs&utm_campaign=licensing-metadata-kit)**.
<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
