# Dashboard de Análise de Salários

Dashboard interativo desenvolvido em Python com Streamlit para análise de salários na área de tecnologia e dados. O projeto permite explorar tendências salariais ao longo dos anos por meio de filtros dinâmicos e visualizações gráficas.

## Preview

<img width="1615" height="920" alt="1" src="https://github.com/user-attachments/assets/ff4ed616-c23b-44bc-8cd9-cf76eb8da2ec" />

<img width="1908" height="861" alt="2" src="https://github.com/user-attachments/assets/fe136ebe-868d-4b79-8c18-a11409c02c94" />

## Sobre o Projeto

Este dashboard foi criado com o objetivo de realizar uma análise exploratória de dados salariais na área de tecnologia, considerando variáveis como senioridade, cargo, tipo de contrato, tamanho da empresa, ano e país de residência.

A aplicação é totalmente interativa e atualiza métricas e gráficos em tempo real de acordo com os filtros selecionados.

## Tecnologias Utilizadas

- Python
- Streamlit
- Pandas
- Plotly Express

## Estrutura dos Dados

O arquivo `dtbs.csv` deve conter as seguintes colunas:

- ano  
- senioridade  
- tipo_emprego  
- tamanho_empresa  
- cargo  
- usd  
- residencia  
- residencia3  

Essas colunas são utilizadas para filtros, cálculos estatísticos e visualizações.

## Funcionalidades

- Filtros interativos por:
  - Ano
  - Senioridade
  - Tipo de contrato
  - Tamanho da empresa

- Métricas gerais:
  - Média salarial
  - Salário máximo
  - Total de registros
  - Cargo mais frequente

- Visualizações gráficas:
  - Média salarial por senioridade
  - Top 5 cargos com maiores salários médios
  - Proporção dos tipos de contrato
  - Mapa com salário médio de Data Scientists por país

- Visualização dos dados filtrados em formato de tabela

## Objetivo do Projeto

Demonstrar habilidades em análise de dados, manipulação de DataFrames, criação de dashboards interativos e visualização de dados, aplicadas a um cenário real de mercado da área de tecnologia



