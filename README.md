# 🚗 Análise de Acidentes em Rodovias Federais Brasileiras — PRF 2024

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-3.0.2-150458?logo=pandas)](https://pandas.pydata.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.8-F7931E?logo=scikitlearn)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.57-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![Folium](https://img.shields.io/badge/Folium-0.20-77B829?logo=folium)](https://python-visualization.github.io/folium/)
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

## 🗂️ Estrutura do Projeto

```
.
├── app/
│   └── app.py                        # Dashboard Streamlit interativo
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

### 🤖 Modelo Preditivo
- **Alvo:** `acidente_fatal` (mortos > 0)
- **Features:** UF, causa, condição meteorológica, dia da semana, período do dia, hora
- **Algoritmo:** Regressão Logística (one-hot encoding)
- **Acurácia:** 74%
- **Recall (fatais):** 62%
- **Principais fatores de risco:** Reação tardia do condutor, Ultrapassagem indevida, Desobediência às normas

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|------------|-----|
| **Pandas / NumPy** | Manipulação e limpeza dos dados |
| **Matplotlib / Seaborn** | Visualizações estáticas |
| **Plotly** | Gráficos interativos (exportados como HTML) |
| **Folium** | Mapas interativos com OpenStreetMap |
| **Scikit-learn** | Regressão Logística e métricas de avaliação |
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

---

## 📝 Post para LinkedIn

> **🚗 73 mil acidentes nas rodovias federais em 2024: o que os dados da PRF revelam?**
>
> Como Cientista da Computação, resolvi mergulhar nos dados abertos da Polícia Rodoviária Federal para entender o panorama dos acidentes em rodovias federais brasileiras.
>
> 📊 Alguns insights:
> • MG, SC e PR lideram em número de ocorrências
> • Reação tardia do condutor é a principal causa de acidentes fatais
> • Sexta-feira é o dia com mais registros
> • Neve e Nevoeiro: condições que mais elevam a letalidade
>
> 🔧 Usei: Python, Pandas, Plotly, Folium, Scikit-learn e Streamlit.
> Código aberto no GitHub: [link]
>
> #DataScience #Python #PRF #SegurançaViária #Portfolio

---

## 📄 Licença

Este projeto está sob a licença MIT. Dados originais disponibilizados pela PRF sob licença de dados abertos.

---

**Desenvolvido por [Seu Nome](https://github.com/GustavoGarciaPereira)**  
🔗 [LinkedIn](https://linkedin.com/in/seu-perfil)
