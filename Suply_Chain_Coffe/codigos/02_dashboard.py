import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pygwalker.api.streamlit import StreamlitRenderer

# ==========================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ==========================================
st.set_page_config(
    page_title="EDA: Coffee Supply Chain Brazil",
    page_icon="☕",
    layout="wide"
)

# (Opcional) Adicione estilos customizados aqui se necessário

# ==========================================
# 2. CARREGAMENTO E LIMPEZA DE DADOS
# ==========================================
@st.cache_data
def load_data():
    """Carrega e realiza a limpeza inicial dos dados."""
    df = pd.read_csv('bases/brazil_coffee_v2_5_1.csv')
    # Limpeza básica
    df = df[df['state'] != "UNKNOWN STATE"]
    # Conversões de tipos se necessário
    df['year'] = df['year'].astype(int)
    return df

try:
    base = load_data()
except FileNotFoundError:
    st.error("Erro: Arquivo 'brazil_coffee_v2_5_1.csv' não encontrado.")
    st.stop()

# ==========================================
# 3. BARRA LATERAL - FILTROS MODULARES
# ==========================================
st.sidebar.header("🔍 Filtros de Análise")

def create_filters(df):
    filters = {}
    
    # Ano
    years = sorted(df['year'].unique().tolist(), reverse=True)
    filters['year'] = st.sidebar.selectbox('Ano', ['Todos'] + years)
    
    # Estado
    states = sorted(df['state'].unique().tolist())
    filters['state'] = st.sidebar.selectbox('Estado', ['Todos'] + states)
    
    # Bioma
    biomes = sorted(df['biome'].unique().tolist())
    filters['biome'] = st.sidebar.selectbox('Bioma', ['Todos'] + biomes)
    
    # Bloco Econômico
    blocs = sorted(df['economic_bloc'].unique().tolist())
    filters['bloc'] = st.sidebar.selectbox('Bloco Econômico', ['Todos'] + blocs)
    
    return filters

filters = create_filters(base)

# Aplicação dos filtros
filtered_df = base.copy()
if filters['year'] != 'Todos':
    filtered_df = filtered_df[filtered_df['year'] == filters['year']]
if filters['state'] != 'Todos':
    filtered_df = filtered_df[filtered_df['state'] == filters['state']]
if filters['biome'] != 'Todos':
    filtered_df = filtered_df[filtered_df['biome'] == filters['biome']]
if filters['bloc'] != 'Todos':
    filtered_df = filtered_df[filtered_df['economic_bloc'] == filters['bloc']]

# ==========================================
# 4. CABEÇALHO E KPIs PRINCIPAIS
# ==========================================
st.title("☕ Exploratory Data Analysis: Coffee Supply Chain")
st.markdown("""
Este dashboard apresenta uma análise detalhada da produção e exportação de café brasileiro, 
focando em eficiência produtiva e tendências de mercado.
""")

col_m1, col_m2, col_m3, col_m4 = st.columns(4)
with col_m1:
    st.metric("Volume Total (t)", f"{filtered_df['volume'].sum():,.0f}")
with col_m2:
    st.metric("Faturamento Total (FOB)", f"US$ {filtered_df['fob'].sum():,.0f}")
with col_m3:
    st.metric("Área Cultivada (ha)", f"{filtered_df['land_use'].sum():,.0f}")
with col_m4:
    avg_eff = (filtered_df['volume'].sum() / filtered_df['land_use'].sum()) if filtered_df['land_use'].sum() > 0 else 0
    st.metric("Eficiência Média (t/ha)", f"{avg_eff:.2f}")

st.divider()

# ==========================================
# 5. ANÁLISE DE PRODUÇÃO E EFICIÊNCIA
# ==========================================
st.subheader("📊 Produção e Eficiência por Estado")

row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    fig_vol = px.bar(
        filtered_df.groupby('state')['volume'].sum().reset_index().sort_values('volume', ascending=False),
        x='state', y='volume', 
        title='Volume Total por Estado',
        labels={'state': 'Estado', 'volume': 'Volume (t)'},
        color_discrete_sequence=['#6F4E37']
    )
    st.plotly_chart(fig_vol, use_container_width=True)

with row1_col2:
    # Cálculo de eficiência (Volume / Área)
    eff_df = filtered_df.groupby('state').agg({'volume': 'sum', 'land_use': 'sum'}).reset_index()
    eff_df['efficiency'] = eff_df['volume'] / eff_df['land_use']
    eff_df = eff_df.sort_values('efficiency', ascending=False)
    
    fig_eff = px.bar(
        eff_df, x='state', y='efficiency',
        title='Eficiência de Produção (Volume/Área)',
        labels={'state': 'Estado', 'efficiency': 't/ha'},
        color_discrete_sequence=['#A67B5B']
    )
    st.plotly_chart(fig_eff, use_container_width=True)

# ==========================================
# 6. ANÁLISE DE MERCADO EXTERNO
# ==========================================
st.subheader("🌎 Destinos e Receita de Exportação")

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    dest_df = filtered_df.groupby('country_of_destination').agg({'volume': 'sum', 'fob': 'sum'}).reset_index()
    dest_df = dest_df.sort_values('volume', ascending=False).head(15)
    
    fig_dest = px.bar(
        dest_df, x='country_of_destination', y='volume', color='fob',
        title='Top 15 Países por Volume (Colorido por Receita)',
        labels={'country_of_destination': 'País', 'volume': 'Volume (t)', 'fob': 'Receita (US$)'},
        color_continuous_scale='Brwnyl'
    )
    st.plotly_chart(fig_dest, use_container_width=True)

with row2_col2:
    # Valor por tonelada (Preço Médio)
    dest_df['price_per_t'] = dest_df['fob'] / dest_df['volume']
    dest_df = dest_df.sort_values('price_per_t', ascending=False)
    
    fig_price = px.bar(
        dest_df, x='country_of_destination', y='price_per_t',
        title='Preço Médio por Tonelada (Top 15 Destinos)',
        labels={'country_of_destination': 'País', 'price_per_t': 'US$/t'},
        color_discrete_sequence=['#D2B48C']
    )
    st.plotly_chart(fig_price, use_container_width=True)

# ==========================================
# 7. EXPLORAÇÃO AVANÇADA (PYGWALKER)
# ==========================================
st.divider()
st.subheader("🔬 Exploração Ad-hoc (Pygwalker)")

show_explorer = st.checkbox("Habilitar Explorador de Dados Interativo", value=False)

if show_explorer:
    st.info("O Pygwalker permite criar visualizações personalizadas arrastando campos.")
    pyg_app = StreamlitRenderer(filtered_df)
    pyg_app.explorer()
else:
    with st.expander("Visualizar Dados Brutos"):
        st.dataframe(filtered_df, use_container_width=True)

# Rodapé
st.caption(f"Dados processados em: {pd.Timestamp.now().strftime('%d/%m/%Y %H:%M:%S')}")

