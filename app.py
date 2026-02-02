import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('dtbs.csv')

# Algumas configurações iniciais da página
st.set_page_config(
    page_title= 'Dashboard Salários Tech',
    page_icon= '💻',
    layout= 'wide'
)

# Filtros na barra lateral
st.sidebar.header('Filtros')
ano = st.sidebar.multiselect(
    'Ano',
    options= df['ano'].unique(),
    default= df['ano'].unique()
    
)

senioridade = st.sidebar.multiselect(
    'Senioridade',
    options= df['senioridade'].unique(),
    default = df['senioridade'].unique()
)

tipo_contrato = st.sidebar.multiselect(
    'Tipo de Contrato',
    options= df['tipo_emprego'].unique(),
    default= df['tipo_emprego'].unique()
)

tamanho_empresa = st.sidebar.multiselect(
    'Tamanho da Empresa',
    options = df['tamanho_empresa'].unique(),
    default= df['tamanho_empresa'].unique()
)

# Filtragem do DataFrame
df1 = df[
    (df['ano'].isin(ano)) &
    (df['senioridade'].isin(senioridade)) &
    (df['tipo_emprego'].isin(tipo_contrato)) &
    (df['tamanho_empresa'].isin(tamanho_empresa))
]

# Título da Página e Subtítulo
st.title('Dashboard de Análise de Salários', text_alignment='center')
st.markdown('Dados de salários na área de dados nos ultimos anos.')

#SubHeader
st.subheader('Métricas Gerais', text_alignment='center')

# Cálculos 
if not df1.empty:
    media_salario = df1['usd'].mean()
    maximo_salario = df1['usd'].max()
    registros_totais = df1.shape[0]
    cargo_freq = df1['cargo'].mode()[0]
else:
    media_salario, maximo_salario, registros_totais, cargo_freq = 0, 0, 0, ''

# Colunas dos cálculos acima
col1, col2, col3, col4 = st.columns(4, 
                                    gap='xxsmall',
                                    vertical_alignment='center', border=True)
col1.metric('Média Salarial', f'${media_salario:,.0f}')
col2.metric('Salário Máximo', f'${maximo_salario:,.0f}')
col3.metric('Registros Totais', f'{registros_totais:,}')
col4.metric('Cargo Mais Frequente', cargo_freq)

# Colunas dos Gráficos
st.subheader('Gráficos', text_alignment='center')
col4, col5 = st.columns(2)

# Gráfico de Média Salárial por Senioridade
with col4:
    if not df1.empty:
        media_sen = df1.groupby('senioridade')['usd'].mean().sort_values(ascending = True).reset_index()
        fig1 = px.bar(
            media_sen,
            x = 'senioridade',
            y = 'usd',
            color_discrete_sequence= ['#00FA9A'],
            title = 'Média Salarial em USD por Senioridade',
            labels={'usd': 'Salário em USD', 'senioridade': 'senioridade'}
        )
        st.plotly_chart(fig1, width='stretch')
    else:
        st.warning('ERRO')

# Gráfico de Média Salarial por Cargo
with col5:
    if not df1.empty:
        media_cargos = df1.groupby('cargo')['usd'].mean().nlargest(5).sort_values(ascending = False).reset_index()
        fig2 = px.bar(
            media_cargos,
            x = 'cargo',
            y = 'usd',
            color_discrete_sequence= ['#FF0000'],
            title = 'Top 5 Salários por Cargo',
            labels={'usd': 'Salário em USD', 'cargo': 'Cargos'}
        )
        st.plotly_chart(fig2, width='stretch')
    else:
        st.warning('ERRO')

col6, col7 = st.columns(2)

#Gráfico comparando a proporção dos tipos de trabalho
with col6:
    if not df1.empty:
        tip_trab = df['tipo_emprego'].value_counts().reset_index()
        tip_trab.columns = ['Tipo de Trabalho', 'Quantidade']
        fig3 = px.pie(tip_trab,
                      names= 'Tipo de Trabalho',
                      values= 'Quantidade',
                      title = 'Proporção dos Tipos de Trabalho')
        st.plotly_chart(fig3, width='stretch')
    else:
        st.warning('ERRO')

# Gráfico comparando salário do cargo de Data Scientist em cada país
with col7:
    if not df1.empty:
        rr = ['Data Scientist']
        rrfilt = df1[df1['cargo'].isin(rr)]
        mediap = (rrfilt.groupby('residencia3')['usd'].mean().reset_index().sort_values('usd', ascending=False))
        fig4 = px.choropleth(mediap,
                             locations='residencia3',
                             color='usd',
                             color_continuous_scale='electric',
                             title='Salário Médio dos Cientistas de Dados',
                             labels={'usd': 'Salário Médio em USD', 'residencia3': 'País'}
                             )
        st.plotly_chart(fig4, width='stretch')
    else:
        st.warning('ERRO')
    
# Dados
st.subheader('Dados do DataFrame', text_alignment='center')
st.dataframe(df1, 
             width='stretch', 
             hide_index=True,
             column_config={'residencia3': None, 'residencia': None})