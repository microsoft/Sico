# Documentation

This directory contains the main documentation for Sico.

| Topic | File |
| --- | --- |
| **Overview**: what Sico is and why it exists | [overview.md](overview.md) |
| **Quick Start**: run Sico locally with Docker or Kind | [quickstart.md](quickstart.md) |
| **Local observability**: inspect and validate traces, metrics, and logs | [observability.md](observability.md) |
| **Technical Report**: full system architecture, Experience Learning pipeline, and design rationale | [technical_report.md](technical_report.md) |
| **Development**: building, testing, and extending Sico | [development.md](development.md) |
| **Roadmap**: direction and what is in / out of scope | [roadmap.md](roadmap.md) |

## Papers

Technical reports and research papers live under [`papers/`](papers/):

- [Sico-GUI: Training GUI Agents through Data and Model Co-Evolution](papers/sico-gui.pdf) (November 2026) · [Model weights](papers/README.md#sico-gui)
- [Beyond Self-Improving Agents: Toward Co-Evolving Human–AI Systems](papers/position-paper.pdf) (EACL 2027)

## Other docs in the repo

- [LLM Hub](../backend/docs/llmhub.md): the unified model runtime API and provider adapters.
- [Examples](../examples/README.md): runnable workflow examples for auth, llmhubs, conversation, knowledge, skills, and sandbox.
- [Android emulator sandbox setup](../sandbox/emulator/setup/README.md): host setup and lifecycle for Windows and macOS.
- [Emulator service API](../sandbox/emulator/README.md): FastAPI endpoints and MuMu-specific service details.
- [LLM Hub builtin models](../core/app/llmhubs/README.md): YAML schema for static model descriptors.
- [Contributing](../CONTRIBUTING.md): how to set up your environment and open PRs.
- [Code of Conduct](../CODE_OF_CONDUCT.md)
- [Security policy](../SECURITY.md)

## Assets

Diagrams and images live under [`images/`](images/).
