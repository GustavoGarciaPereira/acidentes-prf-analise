"""Testes para o módulo src/preprocess.py."""

import pandas as pd
import pytest

from src.preprocess import create_features, load_and_clean


def test_load_and_clean() -> None:
    """Verifica se load_and_clean retorna DataFrame com colunas esperadas."""
    df = load_and_clean("data/datatran2024.csv")

    assert isinstance(df, pd.DataFrame)
    assert "acidente_fatal" in df.columns, "Coluna acidente_fatal ausente"
    assert df["mortos"].dtype == int or df["mortos"].dtype.name == "int64"
    assert df["acidente_fatal"].isin([0, 1]).all()
    assert df.shape[0] > 0, "DataFrame vazio"


def test_create_features() -> None:
    """Verifica se create_features adiciona colunas temporais corretamente."""
    df = pd.DataFrame(
        {
            "data_inversa": ["2024-01-01", "2024-06-15", "2024-12-25"],
            "horario": ["03:00:00", "12:00:00", "22:00:00"],
            "mortos": [0, 1, 0],
            "feridos_leves": [0, 0, 1],
            "feridos_graves": [0, 1, 0],
        }
    )
    df = create_features(df)

    assert "mes" in df.columns
    assert "dia_semana" in df.columns
    assert "hora" in df.columns
    assert "periodo_dia" in df.columns
    assert "gravidade" in df.columns

    # 2024-01-01 foi segunda-feira
    assert df.loc[0, "dia_semana"] == "segunda-feira"
    # 03:00 → Madrugada
    assert df.loc[0, "periodo_dia"] == "Madrugada"
    # 12:00 → Tarde (meio-dia é >= 12)
    assert df.loc[1, "periodo_dia"] == "Tarde"
    # 22:00 → Noite
    assert df.loc[2, "periodo_dia"] == "Noite"
    # mortos=0, feridos_graves=0, feridos_leves=1 → Leve
    assert df.loc[2, "gravidade"] == "Leve"
