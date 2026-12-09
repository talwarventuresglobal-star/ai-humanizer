"""Small deterministic edits for draft text.

These helpers do not infer intent or verify facts. Always review edited text.
"""
from __future__ import annotations

import re

DEFAULT_FILLER_PHRASES = (
    "I hope this email finds you well",
    "It is important to note that",
    "Please be informed that",
    "At the present point in time",
)

PHRASE_REPLACEMENTS = {
    "at the earliest": "as soon as possible",
    "in order to": "to",
    "with regard to": "about",
    "due to the fact that": "because",
}

CONTRACTIONS = {
    "do not": "don't",
    "does not": "doesn't",
    "did not": "didn't",
    "cannot": "can't",
    "will not": "won't",
    "we are": "we're",
    "you are": "you're",
    "it is": "it's",
    "that is": "that's",
    "they are": "they're",
}


def normalize_whitespace(text: str) -> str:
    """Trim line edges and collapse repeated spaces while preserving paragraphs."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines()]
    normalized = "\n".join(lines)
    normalized = re.sub(r"\n{3,}", "\n\n", normalized)
    return normalized.strip()


def _replace_case_insensitive(text: str, source: str, target: str) -> str:
    pattern = re.compile(re.escape(source), re.IGNORECASE)

    def replacement(match: re.Match[str]) -> str:
        found = match.group(0)
        if found.isupper():
            return target.upper()
        if found[:1].isupper():
            return target[:1].upper() + target[1:]
        return target

    return pattern.sub(replacement, text)


def remove_filler_phrases(
    text: str, phrases: tuple[str, ...] = DEFAULT_FILLER_PHRASES
) -> str:
    """Remove selected generic openings/filler; punctuation is left for review."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    result = text
    for phrase in phrases:
        result = _replace_case_insensitive(result, phrase, "")
    return normalize_whitespace(result)


def simplify_phrases(text: str) -> str:
    """Apply a small set of explicit, explainable phrase substitutions."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    result = text
    for source, target in PHRASE_REPLACEMENTS.items():
        result = _replace_case_insensitive(result, source, target)
    return result


def apply_contractions(text: str) -> str:
    """Apply common English contractions; this may not suit every business context."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    result = text
    for source, target in CONTRACTIONS.items():
        result = _replace_case_insensitive(result, source, target)
    return result


def refine_draft(text: str, *, use_contractions: bool = False) -> str:
    """Run the conservative default refinement pipeline on a draft."""
    result = remove_filler_phrases(text)
    result = simplify_phrases(result)
    if use_contractions:
        result = apply_contractions(result)
    return normalize_whitespace(result)
