# Nivesh Core AI Humanizer

A small, transparent Python toolkit for refining draft business communications so they read more naturally, clearly and personally.

The project focuses on practical editing: removing selected filler phrases, applying a consistent tone, and making drafts easier for a human to review before sending.

> **Important:** This tool does not establish who wrote a text, guarantee that text will be judged as human-written, or attempt to evade AI-detection systems. It makes limited, explainable text edits. A person should review every customer-facing message for accuracy, context, compliance and appropriate tone.

## Features

- Normalize excessive whitespace without flattening paragraph structure.
- Remove a small, configurable set of generic filler phrases.
- Replace a few stiff phrases with simpler alternatives.
- Optional conversion of common formal contractions (for example, "do not" to "don't").
- Simple CLI for refining a text file.
- Tests for the deterministic transformations.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

## Python usage

```python
from niveshcore_humanizer import refine_draft

draft = """I hope this email finds you well.

It is important to note that we have received your documents.
We will provide an update at the earliest."""
print(refine_draft(draft, use_contractions=True))
```

## Command line

```bash
niveshcore-humanizer input.txt -o refined.txt --contractions
```

## Customization

The library exposes small functions so teams can decide which edits are appropriate:

- `normalize_whitespace(text)`
- `remove_filler_phrases(text, phrases=...)`
- `simplify_phrases(text)`
- `apply_contractions(text)`
- `refine_draft(text, use_contractions=False)`

Phrase replacement is deliberately conservative and can change nuance. Review the output rather than sending it automatically.

## Responsible use

Do not use the tool to fabricate customer statements, impersonate a person, conceal material facts, or make regulated financial claims. For financial-services communication, verify product details, suitability, risk statements and applicable disclosures with an authorised human reviewer.

## License

MIT. See [LICENSE](LICENSE).