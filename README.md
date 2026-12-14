# MedAgent | Clinical Research AI

![medagent-clinical-ai-platform portfolio hero graphic](docs/hero.svg)


**A research-only healthcare evidence assistant that searches reviewed studies and escalates clinical decisions to qualified professionals.**

![MedAgent | Clinical Research AI — architecture overview](docs/overview.svg)

> **Engineering status:** Implemented and testable domain-level baseline. The banner depicts the intended workflow; API, external tool integrations, model-training pipelines and production deployment are not claimed unless explicitly implemented.

## At a glance

- Reviewed-source evidence filtering
- Source identifiers attached to research matches
- Safety gating for prescriptions and diagnosis queries
- Abstention for insufficient supporting research

## How it works

```mermaid
flowchart LR
 A["Research question"] --> B["Reviewed-study filter"]
 B --> C["Evidence assessment"]
 C --> D["Clinician escalation"]
```

## Implementation

| Layer | Technology | Status |
|---|---|---|
| Domain core | Python 3.10+ standard library | Implemented in [src/core.py](src/core.py) |
| Domain tests | Python unittest | Source included in [tests/test_core.py](tests/test_core.py) |
| Architecture and delivery plan | Mermaid and written ADR-style documentation | [Architecture](docs/architecture.md) |

### Run locally

```bash
python -m unittest discover -s tests -v
```

## Next milestones

1. Introduce FastAPI or service adapters without coupling business rules to transport.
2. Add mocked integration contracts, observability, policy versioning and negative-path integration tests.
3. Benchmark on held-out synthetic or appropriately licensed data, reporting actual results and known limitations.
4. Harden security and conduct staged validation before any real-world deployment.

**Safety & IP:** Do not store credentials or sensitive customer / patient / financial records. Original code is all-rights-reserved ([LICENSE](LICENSE)).
