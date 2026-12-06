import pandas as pd

REQUIRED_COLUMNS = ['назва','ціна_грн','днів_на_тиждень','викладач']

def validate(df):
    """Повертає список проблем; [] —файл у порядку."""
    problems=[]
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        problems.append("Немає колонок: " + ", ".join(missing))
        return problems    
    if df.empty:
        problems.append("Файл не містить рядків")
        return problems

    for col in ["ціна_грн", "днів_на_тиждень"]:
        numeric_col = pd.to_numeric(df[col], errors='coerce')
        if numeric_col.isna().any():
            problems.append(f"Колонка '{col}' має містити лише числа")
    
    return problems
