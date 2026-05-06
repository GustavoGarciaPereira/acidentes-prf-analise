import json, os

cells = []

cells.append({"cell_type":"markdown","metadata":{},"source":["# Analises Geoespaciais Avancadas - Acidentes PRF 2024\n","**3 camadas:** Coropletico (fatalidades por UF), Hotspots (DBSCAN), Trechos criticos (BR+km)\n"]})

src_imports = """import pandas as pd, numpy as np, matplotlib.pyplot as plt, folium, warnings
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
import geopandas as gpd
warnings.filterwarnings('ignore')
print('OK - imports')""".split("\n")
src_imports = [l + "\n" for l in src_imports]
cells.append({"cell_type":"code","metadata":{},"source":src_imports,"outputs":[],"execution_count":None})

src_carga = """df = pd.read_csv('../data/datatran2024.csv', encoding='latin1', sep=';', low_memory=False)
df['mortos'] = df['mortos'].fillna(0).astype(int)
df['latitude'] = pd.to_numeric(df['latitude'], errors='coerce')
df['longitude'] = pd.to_numeric(df['longitude'], errors='coerce')
print(f'Shape: {df.shape} | Com coordenadas: {df[["latitude","longitude"]].notna().all(axis=1).sum()}')""".split("\n")
src_carga = [l + "\n" for l in src_carga]
cells.append({"cell_type":"code","metadata":{},"source":src_carga,"outputs":[],"execution_count":None})

src_geo = """# 1. MAPA COROPLETICO
fatais_uf = df[df['mortos'] > 0].groupby('uf').agg(fatais=('mortos','sum'), acidentes=('mortos','count')).reset_index()
gdf = gpd.read_file('../data/geo/BR_UF_2022.shp')
gdf['sigla'] = gdf['SIGLA_UF']  # Ajuste conforme coluna real
gdf = gdf.merge(fatais_uf, left_on='sigla', right_on='uf', how='left')
gdf['fatais'] = gdf['fatais'].fillna(0).astype(int)
fig, ax = plt.subplots(1, 1, figsize=(12, 10))
gdf.plot(column='fatais', cmap='Reds', linewidth=0.8, edgecolor='black', legend=True,
         legend_kwds={'label': 'Total de Mortos', 'orientation': 'horizontal', 'shrink': 0.6}, ax=ax)
ax.set_title('Fatalidades em Acidentes Rodoviarios por Estado - PRF 2024', fontsize=14, fontweight='bold')
ax.axis('off')
for idx, row in gdf.iterrows():
    if row['fatais'] > 0:
        ax.annotate(f"{row['sigla']}\\n{int(row['fatais'])}", xy=(row.geometry.centroid.x, row.geometry.centroid.y),
                    ha='center', va='center', fontsize=8, color='black', fontweight='bold')
plt.tight_layout()
plt.savefig('../outputs/mapa_coropletico_fatais.png', dpi=150, bbox_inches='tight')
print('OK - mapa_coropletico_fatais.png')""".split("\n")
src_geo = [l + "\n" for l in src_geo]
cells.append({"cell_type":"code","metadata":{},"source":src_geo,"outputs":[],"execution_count":None})

src_dbscan = """# 2. HOTSPOTS DBSCAN
fatais = df[(df['mortos'] > 0) & df['latitude'].notna() & df['longitude'].notna()].copy()
coords = fatais[['latitude','longitude']].values
scaler = StandardScaler()
coords_scaled = scaler.fit_transform(coords)
db = DBSCAN(eps=0.3, min_samples=10).fit(coords_scaled)
fatais['cluster'] = db.labels_
n_clusters = len(set(db.labels_)) - (1 if -1 in db.labels_ else 0)
print(f'Clusters: {n_clusters} | Ruido: {(db.labels_ == -1).sum()} pontos')
# Mapa folium
centro = (-15.78, -47.93)
mapa = folium.Map(location=centro, zoom_start=4, tiles='CartoDB positron')
cores = ['red','blue','green','purple','orange','darkred','lightred','beige','darkblue','darkgreen','cadetblue','darkpurple','white','pink','lightblue','lightgreen','gray','black','lightgray']
for cl in sorted(set(db.labels_)):
    if cl == -1: continue
    pts = fatais[fatais['cluster'] == cl]
    cor = cores[cl % len(cores)]
    for _, row in pts.sample(min(50, len(pts))).iterrows():
        folium.CircleMarker(location=[row['latitude'], row['longitude']], radius=3, color=cor, fill=True,
                            fill_opacity=0.6, popup=f'Cluster {cl}: mortos={int(row[\"mortos\"])}').add_to(mapa)
mapa.save('../outputs/mapa_hotspots.html')
print('OK - mapa_hotspots.html')""".split("\n")
src_dbscan = [l + "\n" for l in src_dbscan]
cells.append({"cell_type":"code","metadata":{},"source":src_dbscan,"outputs":[],"execution_count":None})

src_trechos = """# 3. TRECHOS CRITICOS
df_t = df[df['mortos'] > 0].copy()
df_t['km_faixa'] = (df_t['km'].astype(float).fillna(0) // 10 * 10).astype(int)
top = df_t.groupby(['br','km_faixa']).agg(total_mortos=('mortos','sum'), total_acidentes=('mortos','count')).reset_index()
top = top.sort_values('total_mortos', ascending=False).head(20)
top.to_csv('../outputs/top_trechos_fatais.csv', index=False)
print(top.to_string(index=False))
print('OK - top_trechos_fatais.csv')""".split("\n")
src_trechos = [l + "\n" for l in src_trechos]
cells.append({"cell_type":"code","metadata":{},"source":src_trechos,"outputs":[],"execution_count":None})

for c in cells:
    if c['cell_type'] == 'code':
        c.setdefault('outputs', [])
        c.setdefault('execution_count', None)

notebook = {"cells": cells, "metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}, "nbformat":4,"nbformat_minor":5}
os.makedirs('notebooks', exist_ok=True)
with open('notebooks/analises_geoespaciais.ipynb', 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)
sz = os.path.getsize('notebooks/analises_geoespaciais.ipynb')
print(f'OK - {len(cells)} celulas, {sz} bytes')