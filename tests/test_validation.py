import pandas as pd
from app.validation import validate

# Для перевірки: python -m pytest -q
# Щоб test_output не вважався тестом  -  python -m pytest -v -k "not output" > test_output.txt 2>&1
# або з подробною расшифровкою тестів: python -m pytest -v tests 2>&1 | Out-File -FilePath test_output.txt -Encoding utf8
def test_good_file():
    df = pd.DataFrame({
        "назва": ["Робототехніка", "Малювання"],
        "ціна_грн": [350, 0],
        "днів_на_тиждень": [2, 1],
        "викладач": ["Мороз Наталля", "Лелека Зінаїда"],
    })
    assert validate(df) == []

def test_semicolon_file():
    df = pd.DataFrame({
        "назва;ціна_грн;днів_на_тиждень;викладач": [
            "Робототехніка;350;2;Мороз Наталля"],
        })
    assert validate(df) == ['Немає колонок: назва, ціна_грн, днів_на_тиждень, викладач']

def test_missing_columns():
    df = pd.DataFrame({
        "назва": ["Футбол"],
        "ціна_грн": [100],
    })
    assert validate(df) == ["Немає колонок: днів_на_тиждень, викладач"]

def test_empty_table():
    df = pd.DataFrame(columns=["назва", "ціна_грн", "днів_на_тиждень", "викладач"])
    assert validate(df) == ["Файл не містить рядків"]

def test_validate_non_numeric_price ():
    df = pd.DataFrame({
            "назва": ["Робототехніка", "Малювання"],
            "ціна_грн": [350, 'безкоштовно'],
            "днів_на_тиждень": [2, 1],
            "викладач": ["Мороз Наталля", "Лелека Зінаїда"],
        })
    assert validate(df) == ["Колонка 'ціна_грн' має містити лише числа"]

def test_validate_non_numeric_price_and_days ():
    df = pd.DataFrame({
        "назва": ["Робототехніка", "Малювання"],
        "ціна_грн": [350, 'безкоштовно'],
        "днів_на_тиждень": ['два', 1],
        "викладач": ["Мороз Наталля", "Лелека Зінаїда"],
    })
    assert validate(df) == ["Колонка 'ціна_грн' має містити лише числа", "Колонка 'днів_на_тиждень' має містити лише числа"]

def test_validate_good_numeric ():
    df = pd.DataFrame({
            "назва": ["Робототехніка", "Малювання"],
            "ціна_грн": [350, 200],
            "днів_на_тиждень": [2, 1],
            "викладач": ["Мороз Наталля", "Лелека Зінаїда"],
        })
    assert validate(df) == []