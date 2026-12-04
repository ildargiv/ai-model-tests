import re


def normalize_phone(raw: str) -> str | None:
    if not isinstance(raw, str) or not raw.strip():
        return None

    s = raw.strip()
    if re.search(r"[^0-9+\s().-]", s):
        return None

    digits = re.sub(r"\D", "", s)
    if not digits:
        return None

    if s.startswith("+"):
        if len(digits) < 8 or len(digits) > 15:
            return None
        return "+" + digits

    if len(digits) == 11 and digits.startswith("8"):
        return "+7" + digits[1:]

    if len(digits) == 10:
        return "+1" + digits

    return None


def test_cases():
    assert normalize_phone("+1 (415) 555-2671") == "+14155552671"
    assert normalize_phone("8 (999) 123-45-67") == "+79991234567"
    assert normalize_phone("415.555.2671") == "+14155552671"
    assert normalize_phone("+44 20 7946 0958") == "+442079460958"
    assert normalize_phone("  +7-999-123-45-67  ") == "+79991234567"
    assert normalize_phone("abc123") is None
    assert normalize_phone("") is None
    assert normalize_phone("12345") is None
    assert normalize_phone("+123") is None


if __name__ == "__main__":
    test_cases()
    print("ok")
