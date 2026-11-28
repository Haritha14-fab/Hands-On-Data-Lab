import pandas as pd

def numeric_summary(data, column="Revenue"):
    s = data[column].dropna()
    return pd.Series({
        "count": s.count(), "mean": s.mean(), "median": s.median(),
        "mode": s.mode().iloc[0] if not s.mode().empty else float("nan"),
        "std_dev": s.std(), "variance": s.var(),
        "minimum": s.min(), "q1": s.quantile(.25),
        "q3": s.quantile(.75), "maximum": s.max()
    })
