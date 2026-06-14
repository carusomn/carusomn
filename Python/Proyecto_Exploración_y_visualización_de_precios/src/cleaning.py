# src/cleaning.py

import pandas as pd
import numpy as np
from dateutil.parser import parse

# Detecta automáticamente el formato de fecha
def _detect_date_format(date_str):
    formatos = ["%Y-%m-%d", "%d-%m-%Y", "%m/%d/%Y", "%Y/%m/%d"]

    for fmt in formatos:
        try:
            pd.to_datetime(date_str, format=fmt)
            return fmt
        except:
            pass
    return None

def clean_price_df(df):
    df = df.copy()

    # Normalizar nombres de columnas
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_")
        .str.replace("/", "_")
        .str.lower()
    )

    # Detectar formato de fecha
    if "date" in df.columns:
        sample = df["date"].dropna().iloc[0]
        fmt = _detect_date_format(sample)

        df["date"] = pd.to_datetime(df["date"], format=fmt, errors="coerce")

    # Columnas numéricas
    numeric_cols = ["close_last", "open", "high", "low"]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
            )
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Volumen
    if "volume" in df.columns:
        df["volume"] = (
            df["volume"]
            .astype(str)
            .str.replace(",", "", regex=False)
            .replace("N/A", np.nan)
        )
        df["volume"] = pd.to_numeric(df["volume"], errors="coerce")

    # Ordenar por fecha
    if "date" in df.columns:
        df = df.sort_values("date").reset_index(drop=True)

    return df