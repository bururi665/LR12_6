"""Валидация: российский мобильный телефон.

Запуск: python regex_check.py
"""
import re
import sys

# код оператора либо в паре скобок, либо без скобок: незакрытая скобка — ошибка
PATTERN = re.compile(r"(\+7|8)[\s\-]?(\(\d{3}\)|\d{3})[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}", re.ASCII)

VALID = ['+79161234567', '8 (916) 123-45-67', '8-916-123-45-67', '+7 916 123 45 67', '89161234567']
INVALID = ['+7916123456', '9161234567', '+19161234567', '8 (916) 123-45-6a', '+7 (916) 1234-567-8',
           '8 (916 123-45-67', '8 916) 123-45-67', '+7(916 1234567']


def is_valid(value: str) -> bool:
    return PATTERN.fullmatch(value) is not None


def main() -> int:
    failed = 0
    for value in VALID:
        ok = is_valid(value)
        failed += not ok
        print(f"{'OK  ' if ok else 'FAIL'} valid   {value!r}")
    for value in INVALID:
        ok = not is_valid(value)
        failed += not ok
        print(f"{'OK  ' if ok else 'FAIL'} invalid {value!r}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
