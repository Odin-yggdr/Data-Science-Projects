# EDA Report: Brazilian Coffee Export Analysis

This report documents the Exploratory Data Analysis (EDA) process and findings from the `01_exploration.ipynb` notebook. The objective was to analyze the efficiency and geographical distribution of Brazilian coffee exports.

## 1. Initial Data Assessment & Cleaning
The analysis began with loading the `brazil_coffee_v2_5_1.csv` dataset. 

### Key Questions:
- Is the data geographically complete?
- Are there missing or invalid state values that could skew aggregation?

### Findings:
- Rows with `UNKNOWN STATE` were identified.
- **Action**: These rows were removed to ensure all subsequent state-level analyses were accurate and reliable.

---

## 2. Feature Engineering: Efficiency Metrics
To go beyond raw volume, new metrics were created to evaluate productivity and economic efficiency.

### Hypotheses:
- **H1**: Higher production volume does not necessarily correlate with higher land-use efficiency.
- **H2**: Certain states may have higher revenue per unit of volume (economic efficiency).

### New Metrics:
1. **Production Efficiency (`volume_por_terra`)**: Volume divided by Land Use. This measures yield per hectare.
2. **Economic Efficiency (`vol_por_pagamento`)**: Volume divided by FOB value. This measures the relative "cost-effectiveness" or value density of the product.

### Test Results:
- Different states showed significant variance in `volume_por_terra`, highlighting disparity in agricultural productivity across regions.
- Bar charts comparing mean vs. total efficiency per state were generated to identify outliers and top performers.

---

## 3. Geospatial Enrichment (Geocoding)
To enable map-based visualizations, the dataset was enriched with latitude and longitude coordinates.

### Question:
- How does the export value (FOB) distribute geographically within Brazil and across its global destinations?

### Process:
- Utilized `geopy.geocoders (Nominatim)` to fetch coordinates for:
  - **Origin**: Brazilian states.
  - **Destination**: Exporting countries.
- Merged these coordinates back into the primary dataset.
- **Result**: The cleaned and enriched dataset was saved as `brazil_coffee_v2_5_1.csv`.

---

## 4. Visual Analysis
Advanced visualizations were used to present findings intuitively.

### Density Maps:
- Created a **Plotly Density Map** showing the intensity of exports (FOB value) across Brazilian states.
- Applied the `carto-darkmatter` style for high-contrast visibility of economic hotspots.

### Interactive Exploration:
- Integrated **Pygwalker** (`pyg.walk`) to allow for dynamic, multidimensional exploration of the supply chain factors (Volume, FOB, Biome, Exporter Groups).

---

## 5. Summary of Analytical Journey
The notebook follows a logical progression:
1. **Sanitize**: Clean the data (State level).
2. **Synthesize**: Create new value-driven metrics (Efficiency).
3. **Enrich**: Add spatial dimensions (Geocoding).
4. **Visualize**: Map the economic impact and provide interactive tools for stakeholders.

*Documentation generated for the Supply Chain Coffee Project.*

## 6. Limitations and Future Work
It is important to note that the current data volume and granularity did not allow for the execution of advanced predictive tests or long-term forecasting. For more robust projections, a larger and more longitudinal dataset would be required. However, the present analysis serves as a solid foundational study for exploratory data analysis, providing critical insights into the current state of the coffee supply chain.

---

# Relatório de EDA: Análise da Exportação de Café Brasileiro

Este relatório documenta o processo e as descobertas da Análise Exploratória de Dados (EDA) realizada no notebook `01_exploration.ipynb`. O objetivo foi analisar a eficiência e a distribuição geográfica das exportações de café brasileiro.

## 1. Avaliação Inicial e Limpeza de Dados
A análise começou com o carregamento do conjunto de dados `brazil_coffee_v2_5_1.csv`.

### Questões-Chave:
- Os dados estão geograficamente completos?
- Existem valores de estado ausentes ou inválidos que possam distorcer a agregação?

### Descobertas:
- Foram identificadas linhas com o valor `UNKNOWN STATE` (Estado Desconhecido).
- **Ação**: Essas linhas foram removidas para garantir que todas as análises subsequentes por estado fossem precisas e confiáveis.

---

## 2. Engenharia de Atributos: Métricas de Eficiência
Para ir além do volume bruto, novas métricas foram criadas para avaliar a produtividade e a eficiência econômica.

### Hipóteses:
- **H1**: Um maior volume de produção não se correlaciona necessariamente com uma maior eficiência no uso da terra.
- **H2**: Certos estados podem ter uma receita maior por unidade de volume (eficiência econômica).

### Novas Métricas:
1. **Eficiência de Produção (`volume_por_terra`)**: Volume dividido pelo Uso da Terra. Mede o rendimento por hectare.
2. **Eficiência Econômica (`vol_por_pagamento`)**: Volume dividido pelo valor FOB. Mede a "custo-benefício" relativa ou a densidade de valor do produto.

### Resultados dos Testes:
- Diferentes estados mostraram uma variação significativa em `volume_por_terra`, destacando disparidades na produtividade agrícola entre as regiões.
- Foram gerados gráficos de barras comparando a eficiência média vs. total por estado para identificar discrepâncias e os principais destaques.

---

## 3. Enriquecimento Geoespacial (Geocodificação)
Para permitir visualizações baseadas em mapas, o conjunto de dados foi enriquecido com coordenadas de latitude e longitude.

### Pergunta:
- Como o valor de exportação (FOB) se distribui geograficamente no Brasil e em seus destinos globais?

### Processo:
- Utilizou-se o `geopy.geocoders (Nominatim)` para buscar as coordenadas de:
  - **Origem**: Estados brasileiros.
  - **Destino**: Países de exportação.
- Essas coordenadas foram mescladas de volta ao conjunto de dados principal.
- **Resultado**: O conjunto de dados limpo e enriquecido foi salvo como `brazil_coffee_v2_5_1.csv`.

---

## 4. Análise Visual
Visualizações avançadas foram utilizadas para apresentar as descobertas de forma intuitiva.

### Mapas de Densidade:
- Criado um **Mapa de Densidade Plotly** mostrando a intensidade das exportações (valor FOB) nos estados brasileiros.
- Aplicado o estilo `carto-darkmatter` para visibilidade de alto contraste dos centros econômicos.

### Exploração Interativa:
- Integrado o **Pygwalker** (`pyg.walk`) para permitir uma exploração dinâmica e multidimensional dos fatores da cadeia de suprimentos (Volume, FOB, Bioma, Grupos de Exportadores).

---

## 5. Resumo da Jornada Analítica
O notebook segue uma progressão lógica:
1. **Sanitizar**: Limpar os dados (nível estadual).
2. **Sintetizar**: Criar novas métricas baseadas em valor (Eficiência).
3. **Enriquecer**: Adicionar dimensões espaciais (Geocodificação).
4. **Visualizar**: Mapear o impacto econômico e fornecer ferramentas interativas para os interessados.

*Documentação gerada para o Projeto Supply Chain Coffee.*

## 6. Limitações e Trabalhos Futuros
É importante ressaltar que o volume e a granularidade dos dados atuais não permitiram a execução de testes preditivos avançados ou projeções de longo prazo. Para projeções mais robustas, seria necessário um conjunto de dados mais amplo e longitudinal. No entanto, a presente análise serve como um estudo de base sólido para análise exploratória de dados, fornecendo insights críticos sobre o estado atual da cadeia de suprimentos de café.

