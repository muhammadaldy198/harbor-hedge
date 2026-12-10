# SPDX-License-Identifier: MIT
"""Lock the RULES gate and letter semantics for the entry text."""
import main


def test_gate_characters():
    n = len(main.TEXT)
    assert 1 <= n <= 500, n
    assert n <= 480, n  # strict worker cap under the 500 gate
    assert main.TEXT.strip()


def test_letter_form_and_clarity_markers():
    t = main.TEXT
    assert t.startswith("Dear future me,")
    assert "confirmation" in t
    assert "history" in t
    assert "Me," in t  # sign-off to the future self


def test_pivot_word_last():
    assert main.TEXT.rstrip().endswith("patience")


if __name__ == "__main__":
    test_gate_characters()
    test_letter_form_and_clarity_markers()
    test_pivot_word_last()
    print("OK", len(main.TEXT), "chars")
