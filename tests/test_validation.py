import pandas as pd
from app.valitation import validate

# Для перевірки: python -m pytest -q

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
