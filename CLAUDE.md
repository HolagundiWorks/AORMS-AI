# AORMS-AI: notes for coding agents

Start with [README.md](README.md). Ecosystem rules (names, boundaries, AI direction ADR-0009) are in AORMS-Hub `docs/ecosystem/`; this file
narrows them.

- **Names.** Only AORMS Suite names; package `aorms_ai`, commands `aorms-*`. Earlier names are listed in AORMS-Hub `docs/LEGACY-NAMES.md`.
- **Tool calls target AORMS-Works** through a contract; this repository never writes drawings or estimate databases, and no tool is
  `verified` until it is checked against the application's API.
- **Data licences** are enforced in `aorms_ai.datasets.licence`: a non-commercial source never feeds a commercial training set.
- **Tests before claims.** `pytest` (the torch/transformers tests skip without those extras). A passing smoke run with the tiny model is not
  evidence that the 7B model was trained. Say what was run and what was not.
