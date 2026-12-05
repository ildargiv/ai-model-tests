import re


def normalize_phone(raw: str) -> str | None:
    if raw is None:
        return None
    if not isinstance(raw, str):
        return None
    s = raw.strip()
    if s == "":
        return None

    # Allow only digits, spaces, dashes, parentheses, dots, and a leading plus
    if re.search(r"[A-Za-z]", s):
        return None
    if not re.fullmatch(r"[+\d\s().-]+", s):
        return None

    has_plus = s.startswith("+")
    digits = re.sub(r"\D", "", s)
    if digits == "":
        return None

    if has_plus:
        # + and digits only in meaning; total digits must be reasonable E.164-like (8..15)
        if len(digits) < 8 or len(digits) > 15:
            return None
        return "+" + digits

    # Russian local format: 8XXXXXXXXXX (11 digits total)
    if len(digits) == 11 and digits.startswith("8"):
        return "+7" + digits[1:]

    # US 10-digit local number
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
