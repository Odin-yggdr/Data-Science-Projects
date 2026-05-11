import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import kagglehub
from dash import Dash, dcc, html
from dash.dependencies import Input, Output

path = kagglehub.dataset_download("jawadaahmed/car-sales-analysis-dataset")
csv = os.path.join(path, "car_sales_analysis_dataset.csv")
df = pd.read_csv(csv)

app = Dash(__name__)

year = sorted(list(df['Year'].unique()))
transmission = list(df['Transmission'].unique())

def make_indicator(title_text: str, value, suffix: str = "", number_font_size: int = 36, title_font_size: int = 14):
    fig = go.Figure(go.Indicator(
        mode="number",
        value=value,
        title={"text": title_text, "font": {"size": title_font_size, "color": "#333"}},
        number={"suffix": suffix, "font": {"size": number_font_size, "color": "#111"}}
    ))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', margin=dict(t=6, b=6, l=6, r=6))
    return fig

company_all = df[['Company', 'Selling_Price']].sort_values(by='Selling_Price', ascending=False, ignore_index=True)
nome_empresa_all = company_all['Company'].iloc[0]
valor_company_all = company_all['Selling_Price'].iloc[0]
kpi_company = make_indicator(f"Empresa com Carro mais Caro: {nome_empresa_all}", valor_company_all, number_font_size=34)

km_all = df[['Car_Name', 'Mileage']].sort_values(by='Mileage', ascending=False, ignore_index=True)
nome_carro_km_all = km_all['Car_Name'].iloc[0]
valor_km_all = km_all['Mileage'].iloc[0]
kpi_km = make_indicator(f"Carro com maior KM rodado: {nome_carro_km_all}", valor_km_all, suffix=" km")

cc_all = df[['Car_Name', 'Engine_CC']].sort_values(by='Engine_CC', ascending=False, ignore_index=True)
nome_carro_cc_all = cc_all['Car_Name'].iloc[0]
valor_cc_all = cc_all['Engine_CC'].iloc[0]
kpi_cc = make_indicator(f"Carro com motor mais potente: {nome_carro_cc_all}", valor_cc_all, suffix=" CC")

fig_princing = px.bar(df, x='Car_Name', y='Selling_Price', color='Engine_CC', barmode='group', title='Carros mais Caros')
fig_comp = px.bar(df, x='Car_Name', y='Company', color='Engine_CC', barmode='group', title='Carros por Marca')
fig_fuel = px.pie(df, names='Fuel_Type', title='Gasolina ou Diesel')

fig_table = go.Figure(data=[go.Table(
    header=dict(values=list(df.columns), align='left'),
    cells=dict(values=[df[col] for col in df.columns], align='left')
)])
fig_table.update_layout( paper_bgcolor='rgba(0,0,0,0)', margin=dict(t=6, b=6, l=6, r=6))

@app.callback(
    [
        Output('grafico-comp', 'figure'),
        Output('grafico-pricing', 'figure'),
        Output('grafico-fuel', 'figure'),
        Output('grafico-table', 'figure'),
        Output('kpi-km', 'figure'),
        Output('kpi-cc', 'figure'),
        Output('kpi-company', 'figure')
    ],
    [Input('Year', 'value'),
     Input('transmission', 'value')]
)
def filter_data(selected_year, selected_transmission):
    df_filtered = df.copy()
    if selected_year is not None and selected_year != 'All':
        df_filtered = df_filtered[df_filtered['Year'] == selected_year]
    if selected_transmission is not None and selected_transmission != 'All':
        df_filtered = df_filtered[df_filtered['Transmission'] == selected_transmission]

    if df_filtered.empty:
        empty_fig = go.Figure().update_layout(title="Sem dados para exibir", paper_bgcolor='rgba(0,0,0,0)', margin=dict(t=6, b=6, l=6, r=6))
        kpi_km_empty = make_indicator("Nenhum carro encontrado", 0, suffix=" km")
        kpi_cc_empty = make_indicator("Nenhum carro encontrado", 0, suffix=" CC")
        company_all = df[['Company', 'Selling_Price']].sort_values(by='Selling_Price', ascending=False, ignore_index=True)
        nome_empresa_all = company_all['Company'].iloc[0]
        valor_company_all = company_all['Selling_Price'].iloc[0]
        kpi_company_empty = make_indicator(f"Empresa com Carro mais Caro: {nome_empresa_all}", 0)
        return empty_fig, empty_fig, empty_fig, empty_fig, kpi_km_empty, kpi_cc_empty, kpi_company_empty

    company = df_filtered[['Company', 'Selling_Price']].sort_values(by='Selling_Price', ascending=False, ignore_index=True)
    nome_empresa = company['Company'].iloc[0]
    valor_company = company['Selling_Price'].iloc[0]
    kpi_company_filtered = make_indicator(f"Empresa com Carro mais Caro: {nome_empresa}", valor_company, number_font_size=34)

    km = df_filtered[['Car_Name', 'Mileage']].sort_values(by='Mileage', ascending=False, ignore_index=True)
    nome_carro_km = km['Car_Name'].iloc[0]
    valor_km = km['Mileage'].iloc[0]
    kpi_km_filtered = make_indicator(f"Carro com maior KM rodado: {nome_carro_km}", valor_km, suffix=" km")

    cc = df_filtered[['Car_Name', 'Engine_CC']].sort_values(by='Engine_CC', ascending=False, ignore_index=True)
    nome_carro_cc = cc['Car_Name'].iloc[0]
    valor_cc = cc['Engine_CC'].iloc[0]
    kpi_cc_filtered = make_indicator(f"Carro com motor mais potente: {nome_carro_cc}", valor_cc, suffix=" CC")

    fig_princing_f = px.bar(df_filtered, x='Car_Name', y='Selling_Price', color='Engine_CC', barmode='group', title='Carros mais Caros')
    fig_comp_f = px.bar(df_filtered, x='Car_Name', y='Company', color='Engine_CC', barmode='group', title='Carros por Marca')
    fig_fuel_f = px.pie(df_filtered, names='Fuel_Type', title='Gasolina ou Diesel')

    fig_table_f = go.Figure(data=[go.Table(
        header=dict(values=list(df_filtered.columns), align='left'),
        cells=dict(values=[df_filtered[col] for col in df_filtered.columns], align='left')
    )])
    fig_table_f.update_layout( paper_bgcolor='rgba(0,0,0,0)', margin=dict(t=6, b=6, l=6, r=6))

    return fig_comp_f, fig_princing_f, fig_fuel_f, fig_table_f, kpi_km_filtered, kpi_cc_filtered, kpi_company_filtered

app.layout = html.Div(
    style={
        'backgroundColor': '#F4F6F8',
        'minHeight': '80vh',
        'padding': '30px',
        'fontFamily': 'Segoe UI'
    },
    children=[
        html.H1("DASHBOARD DE VENDAS DE CARROS",
                style={
                    'color': '#2A86E2',
                    'fontFamily': 'Arial Black',
                    'textAlign': 'center',
                    'fontSize': '42px',
                    'marginBottom': '24px'
                }),

        html.Div(
            style={'display': 'flex', 'gap': '24px', 'width':'100%'},
            children=[
                html.Div(
                    style={
                        'width':'10%',
                        'backgroundColor': '#2A86E2',
                        'borderRadius': '10px',
                        'padding': '16px',
                        'boxShadow': '0 4px 12px rgba(0,0,0,0.08)',
                        'display': 'flex',
                        'flexDirection': 'column',
                        'alignItems': 'stretch'
                    },
                    children=[
                        dcc.Dropdown(
                            id='Year',
                            options=[{'label': 'All', 'value': 'All'}] + [{'label': y, 'value': y} for y in year],
                            value='All',
                            style={'width': '100%', 'marginBottom': '12px'}
                        ),
                        dcc.Dropdown(
                            id='transmission',
                            options=[{'label': 'All', 'value': 'All'}] + [{'label': y, 'value': y} for y in transmission],
                            value='All',
                            style={'width': '100%'}
                        )
                    ]
                ),

                html.Div(
                    style={'flex': '1', 'display': 'flex', 'flexDirection': 'column'},
                    children=[
                        html.Div(
                            style={'display': 'flex', 'gap': '16px', 'marginBottom': '20px', 'width':'90%'},
                            children=[
                                html.Div(
                                    style={
                                        'flex': '1',
                                        'backgroundColor': '#FFFFFF',
                                        'borderRadius': '8px',
                                        'boxShadow': '0 2px 6px rgba(0,0,0,0.1)',
                                        'padding': '12px',
                                        'height': '140px'
                                    },
                                    children=[
                                        dcc.Graph(id='kpi-company', figure=kpi_company, config={'displayModeBar': False}, style={'height': '100%'})
                                    ]
                                ),
                                html.Div(
                                    style={
                                        'flex': '1',
                                        'backgroundColor': '#FFFFFF',
                                        'borderRadius': '8px',
                                        'boxShadow': '0 2px 6px rgba(0,0,0,0.1)',
                                        'padding': '12px',
                                        'height': '140px',
                                    },
                                    children=[
                                        dcc.Graph(id='kpi-km', figure=kpi_km, config={'displayModeBar': False}, style={'height': '100%'})
                                    ]
                                ),
                                html.Div(
                                    style={
                                        'flex': '1',
                                        'backgroundColor': '#FFFFFF',
                                        'borderRadius': '8px',
                                        'boxShadow': '0 2px 6px rgba(0,0,0,0.1)',
                                        'padding': '12px',
                                        'height': '140px'
                                    },
                                    children=[
                                        dcc.Graph(id='kpi-cc', figure=kpi_cc, config={'displayModeBar': False}, style={'height': '100%'})
                                    ]
                                )
                            ]
                        ),

                        html.Div(
                            style={'display': 'flex', 'gap': '16px', 'marginBottom': '20px', 'justifyContent': 'flex-start',  'width':'90%'},
                            children=[
                                dcc.Graph(
                                    id='grafico-comp',
                                    figure=fig_comp,
                                    style={
                                        'width': '32%',
                                        'padding': '12px',
                                        'backgroundColor': '#FFFFFF',
                                        'borderRadius': '8px'
                                    }
                                ),
                                dcc.Graph(
                                    id='grafico-pricing',
                                    figure=fig_princing,
                                    style={
                                        'width': '32%',
                                        'minWidth': '260px',
                                        'padding': '12px',
                                        'backgroundColor': '#FFFFFF',
                                        'borderRadius': '8px'
                                    }
                                ),
                                dcc.Graph(
                                    id='grafico-fuel',
                                    figure=fig_fuel,
                                    style={
                                        'width': '32%',
                                        'minWidth': '180px',
                                        'padding': '12px',
                                        'backgroundColor': '#FFFFFF',
                                        'borderRadius': '8px'
                                    }
                                )
                            ]
                        ),

                        html.Div(
                            style={
                                'backgroundColor': '#FFFFFF',
                                'borderRadius': '28px',
                                'boxShadow': '0 10px 6px rgba(0,0,0,0.1)',
                                'padding': '16px',
                                'flex': '1',
                                'width': '89%',

                            },

                            children=[
                                html.H3(
                                    "Tabela de Vendas",
                                    style={
                                        'color': '#2A86E2',
                                        'fontFamily': 'Arial Black',
                                        'textAlign': 'center',
                                        'marginBottom': '12px'
                                    }
                                ),
                                dcc.Graph(id='grafico-table', figure=fig_table, style={'height': '360px'})
                            ]
                        )
                    ]
                )
            ]
        )
    ]
)


if __name__ == '__main__':
    app.run(debug=True)
