"""
🚗 Dashboard Interativo — Acidentes PRF 2024
Streamlit + Folium + Plotly
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
from pathlib import Path

# ---------- CONFIG ----------
st.set_page_config(
    page_title="Acidentes PRF 2024",
    page_icon="🚗",
    layout="wide",
)

CACHE_PATH = Path(__file__).resolve().parent.parent / "data" / "datatran2024.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(CACHE_PATH, encoding="latin1", sep=";")
    df["data_inversa"] = pd.to_datetime(df["data_inversa"])
    df["hora"] = pd.to_datetime(df["horario"], format="%H:%M:%S", errors="coerce").dt.hour
    df["mortos"] = df["mortos"].fillna(0).astype(int)
    df["feridos"] = df["feridos"].fillna(0).astype(int)
    df["acidente_fatal"] = (df["mortos"] > 0).astype(int)
    df["causa_acidente"] = df["causa_acidente"].fillna("Nao informado")
    df["condicao_metereologica"] = df["condicao_metereologica"].fillna("Nao informado")
    return df


@st.cache_data
def load_data_sample(n=3000):
    """Amostra para performance do mapa."""
    df = load_data()
    fatal = df[df["acidente_fatal"] == 1]
    nao_fatal = df[df["acidente_fatal"] == 0].sample(
        min(n, len(df[df["acidente_fatal"] == 0])), random_state=42
    )
    return pd.concat([fatal, nao_fatal]).dropna(subset=["latitude", "longitude"])


# ---------- SIDEBAR ----------
st.sidebar.title("🔍 Filtros")
df_full = load_data()

ufs = sorted(df_full["uf"].dropna().unique())
uf_sel = st.sidebar.multiselect("Estado(s)", ufs, default=[])

causas = sorted(df_full["causa_acidente"].dropna().unique())
causa_sel = st.sidebar.multiselect("Causa do acidente", causas, default=[])

if st.sidebar.checkbox("Mostrar apenas acidentes fatais"):
    df_filtered = df_full[df_full["acidente_fatal"] == 1]
else:
    df_filtered = df_full.copy()

if uf_sel:
    df_filtered = df_filtered[df_filtered["uf"].isin(uf_sel)]
if causa_sel:
    df_filtered = df_filtered[df_filtered["causa_acidente"].isin(causa_sel)]

# ---------- HEADER ----------
st.title("🚗 Acidentes em Rodovias Federais — PRF 2024")
st.markdown(
    f"Dados reais da Polícia Rodoviária Federal. "
    f"**{len(df_filtered):,}** acidentes exibidos "
    f"(de **{len(df_full):,}** totais em 2024)."
)

# ---------- KPI CARDS ----------
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Acidentes", f"{len(df_filtered):,}")
with col2:
    mortes = int(df_filtered["mortos"].sum())
    st.metric("Mortes", f"{mortes:,}")
with col3:
    feridos = int(df_filtered["feridos"].sum())
    st.metric("Feridos", f"{feridos:,}")
with col4:
    fatais_pct = df_filtered["acidente_fatal"].mean() * 100
    st.metric("% Fatais", f"{fatais_pct:.1f}%")

# ---------- GRÁFICO: TOP CAUSAS ----------
st.subheader("📊 Top 10 Causas de Acidentes")
top_causas = (
    df_filtered["causa_acidente"]
    .value_counts()
    .head(10)
    .reset_index(name="total")
    .rename(columns={"causa_acidente": "causa"})
)
fig_causas = px.bar(
    top_causas,
    x="total",
    y="causa",
    orientation="h",
    title="Causas mais frequentes",
    color="total",
    color_continuous_scale="Reds",
)
fig_causas.update_layout(yaxis={"categoryorder": "total ascending"}, height=400)
st.plotly_chart(fig_causas, use_container_width=True)

# ---------- DUAS COLUNAS ----------
col_esq, col_dir = st.columns(2)

with col_esq:
    st.subheader("📅 Acidentes por Dia da Semana")
    dias_ordem = [
        "segunda-feira",
        "terça-feira",
        "quarta-feira",
        "quinta-feira",
        "sexta-feira",
        "sábado",
        "domingo",
    ]
    if "dia_semana" in df_filtered.columns:
        dias_counts = df_filtered["dia_semana"].value_counts()
        dias_df = (
            pd.DataFrame({"dia_semana": dias_ordem})
            .merge(dias_counts.rename("total"), on="dia_semana", how="left")
            .fillna(0)
        )
        fig_dias = px.bar(
            dias_df, x="dia_semana", y="total", color="total", color_continuous_scale="Blues"
        )
        fig_dias.update_layout(height=350)
        st.plotly_chart(fig_dias, use_container_width=True)

with col_dir:
    st.subheader("⏰ Acidentes por Hora do Dia")
    if "hora" in df_filtered.columns:
        hora_counts = df_filtered["hora"].value_counts().sort_index().reset_index()
        hora_counts.columns = ["hora", "total"]
        fig_hora = px.line(
            hora_counts, x="hora", y="total", markers=True, title="Distribuição horária"
        )
        fig_hora.update_layout(height=350)
        st.plotly_chart(fig_hora, use_container_width=True)

# ---------- MAPA ----------
st.subheader("🗺️ Mapa de Acidentes")
st.markdown("Amostra de até 3.000 pontos para performance. Vermelho = fatal, Azul = não fatal.")

df_mapa = load_data_sample(3000)
if uf_sel:
    df_mapa = df_mapa[df_mapa["uf"].isin(uf_sel)]

if len(df_mapa) > 0:
    mapa = folium.Map(location=[-15.78, -47.93], zoom_start=4, tiles="CartoDB positron")
    for _, row in df_mapa.iterrows():
        cor = "red" if row["acidente_fatal"] == 1 else "blue"
        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=2,
            color=cor,
            fill=True,
            fill_opacity=0.6,
            popup=f"{row['uf']} - BR{row['br']} km{row['km']}<br>{row['causa_acidente']}",
        ).add_to(mapa)
    st_folium(mapa, width=None, height=500)
else:
    st.warning("Nenhum acidente com coordenadas válidas para os filtros selecionados.")

# ---------- TOP TRECHOS PERIGOSOS ----------
st.subheader("⚠️ Top 10 Trechos Mais Perigosos (BR + km)")
df_trechos = (
    df_filtered.groupby(["br", "km", "uf"])
    .agg(
        total_acidentes=("id", "count"),
        total_mortos=("mortos", "sum"),
        total_feridos=("feridos", "sum"),
    )
    .reset_index()
    .sort_values("total_acidentes", ascending=False)
    .head(10)
)
st.dataframe(
    df_trechos,
    column_config={
        "br": "BR",
        "km": "KM",
        "uf": "UF",
        "total_acidentes": "Acidentes",
        "total_mortos": "Mortos",
        "total_feridos": "Feridos",
    },
    use_container_width=True,
    hide_index=True,
)

# ---------- FOOTER ----------
st.markdown("---")
st.markdown(
    "**Fonte:** [PRF — Dados Abertos](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-acidentes) | "
    "**Projeto:** github.com/GustavoGarciaPereira/acidentes-prf-2024"
)
