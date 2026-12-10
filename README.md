# Workflow Event Sequence Gap Detector

**GOVIND AI LABS — Govind Singh Kushwah**

Detect missing sequence ranges, repeated sequence numbers and out-of-order workflow events by stream.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Supplied fictional sequence numbers must start at 1 per stream. Missing ranges only through maximum observed sequence; no live log ingestion.

## Research Context and Attribution

- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) — previously reported license metadata: MIT; research reference only.
- [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) — previously reported license metadata: MIT; research reference only.
- [microsoft/autogen](https://github.com/microsoft/autogen) — previously reported license metadata: CC-BY-4.0; research reference only.

Independently written with AI assistance. No upstream code, datasets, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
