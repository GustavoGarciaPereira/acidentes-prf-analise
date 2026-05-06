from typing import Optional

import numpy as np
import pandas as pd


def load_and_clean(path: str) -> pd.DataFrame:
    """Carrega CSV da PRF, trata nulos e cria target acidente_fatal.

    Parameters
    ----------
    path : str
        Caminho para o arquivo datatran2024.csv.

    Returns
    -------
    pd.DataFrame
        DataFrame limpo com colunas: data_inversa, horario, uf, br, km,
        mortos, feridos_leves, feridos_graves, latitude, longitude,
        causa_acidente, condicao_metereologica, tipo_acidente, fase_dia,
        sentido_via, acidente_fatal.
    """
    df = pd.read_csv(path, encoding="latin1", sep=";", low_memory=False)

    # Tratar nulos em colunas categoricas
    for col in [
        "causa_acidente",
        "condicao_metereologica",
        "tipo_acidente",
        "fase_dia",
        "sentido_via",
    ]:
        df[col] = df[col].fillna("Nao informado")

    # Tratar nulos em colunas numericas
    df["mortos"] = df["mortos"].fillna(0).astype(int)
    df["feridos_leves"] = df["feridos_leves"].fillna(0).astype(int)
    df["feridos_graves"] = df["feridos_graves"].fillna(0).astype(int)

    # Coordenadas
    df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
    df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

    # Target
    df["acidente_fatal"] = (df["mortos"] > 0).astype(int)

    return df


def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Cria features temporais: mes, dia_semana, hora, periodo_dia.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame com colunas data_inversa e horario.

    Returns
    -------
    pd.DataFrame
        DataFrame com colunas adicionadas (mes, dia_semana, hora,
        periodo_dia).
    """
    df = df.copy()

    # Data
    df["data"] = pd.to_datetime(df["data_inversa"], errors="coerce")
    df["mes"] = df["data"].dt.month

    # Dia da semana (fallback se locale falhar)
    dias_map = {
        0: "segunda-feira",
        1: "terca-feira",
        2: "quarta-feira",
        3: "quinta-feira",
        4: "sexta-feira",
        5: "sabado",
        6: "domingo",
    }
    df["dia_semana"] = df["data"].dt.dayofweek.map(dias_map)

    # Hora
    df["hora"] = (
        pd.to_datetime(df["horario"], format="%H:%M:%S", errors="coerce")
        .dt.hour.fillna(0)
        .astype(int)
    )

    # Periodo do dia
    def _periodo(h: int) -> str:
        if h < 6:
            return "Madrugada"
        elif h < 12:
            return "Manha"
        elif h < 18:
            return "Tarde"
        return "Noite"

    df["periodo_dia"] = df["hora"].apply(_periodo)

    # Classificacao de gravidade
    def _classificar(row: pd.Series) -> str:
        if row["mortos"] > 0:
            return "Fatal"
        if row["feridos_graves"] > 0:
            return "Grave"
        if row["feridos_leves"] > 0:
            return "Leve"
        return "Sem feridos"

    df["gravidade"] = df.apply(_classificar, axis=1)

    return df
