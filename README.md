# 🚗 Análise de Acidentes em Rodovias Federais Brasileiras — PRF 2024

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-3.0.2-150458?logo=pandas)](https://pandas.pydata.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.8-F7931E?logo=scikitlearn)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-3.2-EC4224?logo=xgboost)](https://xgboost.readthedocs.io/)
[![LightGBM](https://img.shields.io/badge/LightGBM-4.6-6C3BAA?logo=lightgbm)](https://lightgbm.readthedocs.io/)
[![SHAP](https://img.shields.io/badge/SHAP-0.51-FF6F00?logo=shap)](https://shap.readthedocs.io/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.57-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![Folium](https://img.shields.io/badge/Folium-0.20-77B829?logo=folium)](https://python-visualization.github.io/folium/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Tests](https://img.shields.io/badge/tests-pytest-green)](https://docs.pytest.org/)
[![Licence](https://img.shields.io/badge/Licence-MIT-green)](LICENSE)

Análise exploratória completa dos **acidentes de trânsito em rodovias federais brasileiras no ano de 2024**, utilizando dados abertos da **Polícia Rodoviária Federal (PRF)**. O projeto inclui visualizações interativas, mapas de calor, modelo preditivo de classificação e um dashboard Streamlit.

> 🔗 **Fonte dos dados:** [Dados Abertos da PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-acidentes)

---

## 📊 Principais Descobertas

| Insight | Resultado |
|---------|-----------|
| **Total de acidentes** | ~73.000 registros em 2024 |
| **Estados com mais acidentes** | Minas Gerais, Santa Catarina, Paraná (top 3) |
| **Principal causa de acidentes fatais** | Reação tardia ou ineficiente do condutor |
| **Dia mais crítico** | Sexta-feira concentra mais ocorrências |
| **Condição meteorológica mais perigosa** | Neve (maior proporção de fatais), seguida por Nevoeiro |
| **Horário de pico** | Entre 14h e 18h |
| **Acurácia do modelo preditivo** | 74% (Recall para acidentes fatais: 62%) |

---

## 🧪 Qualidade de Código

O projeto segue boas práticas de engenharia de software:

| Prática | Ferramenta | Como usar |
|---------|------------|-----------|
| **Formatação** | [Black](https://black.readthedocs.io/) (line-length=100) | `venv/bin/black src/ tests/ app/` |
| **Ordenação de imports** | [isort](https://pycqa.github.io/isort/) (profile black) | `venv/bin/isort src/ tests/` |
| **Testes unitários** | [pytest](https://docs.pytest.org/) | `venv/bin/python -m pytest tests/ -v` |
| **Type hints** | PEP 484 | Presentes em todo o `src/` |

### Módulos

```
src/
├── __init__.py
└── preprocess.py          # load_and_clean() + create_features()
```

- `load_and_clean(path)` → carrega CSV, trata nulos, cria `acidente_fatal`
- `create_features(df)` → adiciona `mes`, `dia_semana`, `hora`, `periodo_dia`, `gravidade`

## 🗂️ Estrutura do Projeto

```
.
├── app/
│   └── app.py                        # Dashboard Streamlit interativo
├── src/
│   ├── __init__.py
│   └── preprocess.py                 # Funções modulares de pré-processamento
├── tests/
│   ├── __init__.py
│   └── test_preprocess.py            # Testes unitários com pytest
├── data/
│   └── datatran2024.csv              # Dataset original (ignorado no git)
├── notebooks/
│   ├── analise_prf.ipynb             # Notebook principal com EDA + mapas + modelo
│   └── analise_prf_executado.ipynb   # Notebook com outputs executados
├── outputs/
│   ├── acidentes_por_estado.html     # Gráfico Plotly interativo
│   ├── top10_causas_fatais.html      # Gráfico Plotly interativo
│   ├── heatmap_dia_hora.html         # Heatmap Plotly
│   ├── condicao_meteo_gravidade.html # Gráfico Plotly interativo
│   ├── mapa_acidentes_fatais.html    # Mapa Folium com acidentes fatais
│   ├── importancia_features.html     # Importância das features do modelo
│   └── matriz_confusao.png           # Matriz de confusão
├── .gitignore
├── pyproject.toml                     # Configuração de ferramentas (black, isort, pytest)
├── README.md
└── requirements.txt
```

---

## 🚀 Como Executar

### 1. Pré-requisitos

- Python 3.8+
- Git

### 2. Clonar e configurar ambiente

```bash
git clone https://github.com/GustavoGarciaPereira/prf-acidentes-2024.git
cd prf-acidentes-2024
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou: venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### 3. Baixar os dados

Baixe o arquivo `datatran2024.csv` (Agrupados por ocorrência) do [site da PRF](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-acidentes) e coloque em `data/`.

### 4. Executar o notebook

```bash
jupyter notebook notebooks/analise_prf.ipynb
```

Ou execute via linha de comando para gerar os outputs:

```bash
jupyter nbconvert --to notebook --execute notebooks/analise_prf.ipynb --output analise_prf_executado.ipynb --output-dir notebooks
```

### 5. Dashboard Streamlit

```bash
streamlit run app/app.py
```

---

## 📈 Análises Realizadas

### 🔍 Análise Exploratória (EDA)
- Distribuição de acidentes por estado (MG, SC, PR lideram)
- Top 10 causas de acidentes fatais
- Heatmap dia da semana × hora
- Relação condição meteorológica × gravidade
- Período do dia mais crítico

### 🗺️ Análise Espacial
- Mapa de calor com ~2.500 acidentes fatais georreferenciados
- Clusters por região via Folium
- Marcadores com pop-ups informativos (causa, tipo, mortos)

### 🤖 Modelo Preditivo — Baseline
- **Alvo:** `acidente_fatal` (mortos > 0)
- **Features:** UF, causa, condição meteorológica, dia da semana, período do dia, hora
- **Algoritmo:** Regressão Logística (one-hot encoding)
- **Acurácia:** 74%
- **Recall (fatais):** 62%
- **Principais fatores de risco:** Reação tardia do condutor, Ultrapassagem indevida, Desobediência às normas

### 🗺️ Análises Geoespaciais Avançadas (`analises_geoespaciais.ipynb`)
Três camadas geoespaciais sobre os acidentes fatais:

1. **Mapa Coroplético por Estado** — total de mortos por UF, sobreposto ao shapefile do IBGE
   - ![mapa_coropletico_fatais.png](outputs/mapa_coropletico_fatais.png)

2. **Hotspots com DBSCAN** — clustering dos acidentes fatais (eps=0.3, min_samples=10) → 3 clusters identificados
   - Mapa interativo: [outputs/mapa_hotspots.html](outputs/mapa_hotspots.html)

3. **Ranking de Trechos Críticos** — agrupamento por BR + faixa de km (dezenas), ordenado por total de mortos
   - Top 3 trechos: BR-116/km 280 (47 mortos), BR-116/km 0 (30), BR-101/km 40 (30)
   - CSV: [outputs/top_trechos_fatais.csv](outputs/top_trechos_fatais.csv)

### 🧠 Modelagem Avançada (`modelagem_avancada.ipynb`)
Comparação de 4 algoritmos com otimização de hiperparâmetros e explicabilidade SHAP:

| Modelo | AUC-ROC | Recall (Fatais) | Precision (Fatais) |
|--------|---------|-----------------|-------------------|
| Regressão Logística (balanced) | **0.738** | **0.601** | 0.153 |
| LightGBM (balanced) | 0.707 | 0.542 | 0.160 |
| Random Forest (balanced) | 0.697 | 0.411 | 0.164 |
| XGBoost (scale_pos_weight) | 0.647 | 0.357 | 0.164 |

- **Otimização:** GridSearchCV no XGBoost (melhores params: max_depth=6, n_estimators=100)
- **Amostragem:** 30.000 registros (estratificada) para performance
- **Balanceamento:** `class_weight='balanced'` nos modelos (sem SMOTE)
- **Explicabilidade:** SHAP Summary Plot com top 15 features
- **📈 Curvas ROC:** [outputs/roc_comparison.png](outputs/roc_comparison.png)
- **📊 SHAP:** [outputs/shap_summary.png](outputs/shap_summary.png)

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|------------|-----|
| **Pandas / NumPy** | Manipulação e limpeza dos dados |
| **Matplotlib / Seaborn** | Visualizações estáticas |
| **Plotly** | Gráficos interativos (exportados como HTML) |
| **Folium** | Mapas interativos com OpenStreetMap e clusters |
| **Geopandas** | Dados geoespaciais e mapas coropléticos |
| **DBSCAN (Scikit-learn)** | Detecção de hotspots de acidentes fatais |
| **Scikit-learn** | Regressão Logística, Random Forest, GridSearchCV e métricas |
| **XGBoost / LightGBM** | Modelos gradient boosting para comparação |
| **SHAP** | Explicabilidade e importância de features |
| **Imbalanced-learn** | SMOTE para balanceamento de classes |
| **Streamlit** | Dashboard interativo para exploração dos dados |
| **Jupyter Notebook** | Documentação da análise |

---

## 📱 Dashboard Streamlit

O dashboard oferece:
- **Filtro por estado** — visualize dados de qualquer UF
- **Filtro por tipo de acidente** — seletor multivalorado
- **Gráfico de causas** — top causas com contagem
- **Mapa interativo** — acidentes georreferenciados com pop-ups
- **Top 10 trechos perigosos** — km + BR mais críticos

Para rodar:
```bash
streamlit run app/app.py
```

**Desenvolvido por [Gustavo](https://github.com/GustavoGarciaPereira)**
