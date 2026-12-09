import pytest

from niveshcore_humanizer import (
    apply_contractions,
    normalize_whitespace,
    refine_draft,
    remove_filler_phrases,
    simplify_phrases,
)


def test_normalize_whitespace_preserves_paragraphs():
    assert normalize_whitespace("  Hello   there.  \n\n\nNext line. ") == "Hello there.\n\nNext line."


def test_remove_default_filler_phrase():
    result = remove_filler_phrases("I hope this email finds you well.\nYour request is received.")
    assert "I hope this email finds you well" not in result
    assert "Your request is received." in result


def test_simplify_phrases():
    assert simplify_phrases("We will respond at the earliest.") == "We will respond as soon as possible."


def test_contractions_are_optional_and_case_insensitive():
    assert apply_contractions("We are ready. Do not worry.") == "We're ready. Don't worry."


def test_refine_draft_pipeline():
    result = refine_draft("Please be informed that we are ready.", use_contractions=True)
    assert result == "we're ready."


def test_non_string_input_rejected():
    with pytest.raises(TypeError):
        normalize_whitespace(None)
