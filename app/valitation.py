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