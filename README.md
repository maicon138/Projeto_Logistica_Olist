# 🚚 Logística Olist — Análise de Pedidos e Entregas

## 📌 Sobre o projeto

Projeto de Business Intelligence desenvolvido com o objetivo de analisar o desempenho logístico da operação de e-commerce da Olist, explorando indicadores de pedidos, faturamento, entregas, atrasos e desempenho regional.

A solução utiliza Excel, Python, Pandas, SQL Server e Power BI, integrando exploração, tratamento, auditoria, modelagem e visualização de dados para transformar informações operacionais em indicadores estratégicos.

## 🎯 Objetivos de negócio

- Avaliar o desempenho das entregas.
- Identificar o percentual de pedidos entregues no prazo.
- Analisar atrasos e tempo médio de entrega.
- Acompanhar faturamento e volume de pedidos.
- Identificar categorias de produtos com maior faturamento.
- Comparar o desempenho logístico entre estados.
- Monitorar indicadores em relação às metas estabelecidas.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Excel | Exploração e análise inicial dos dados |
| Python | Auditoria e processamento dos dados |
| Pandas | Manipulação, tratamento e validação |
| SQL Server | Armazenamento, consultas e views analíticas |
| PyODBC | Conexão entre Python e SQL Server |
| SQLAlchemy | Integração e execução das operações no banco |
| Power BI | Modelagem, indicadores e dashboard |
| DAX | Desenvolvimento de medidas e KPIs |

## 🏗️ Arquitetura da solução

O projeto foi desenvolvido em quatro etapas principais:

1. **Excel:** exploração inicial dos dados e análise de indicadores.
2. **Python e Pandas:** auditoria da qualidade, identificação de inconsistências e validação dos dados.
3. **SQL Server:** armazenamento em tabelas staging, consultas analíticas e criação de views.
4. **Power BI:** modelagem de dados, medidas DAX, indicadores e dashboard executivo.

## 🔍 Tratamento e qualidade dos dados

Foram realizadas verificações de qualidade e consistência, incluindo:

- Identificação de valores nulos.
- Verificação de registros duplicados.
- Validação de identificadores únicos e chaves compostas.
- Análise de consistência cronológica das datas.
- Verificação de valores financeiros.
- Padronização da regra de cálculo de atraso.
- Comparação dos indicadores entre Python e SQL Server.

## 🧩 Desafios técnicos e soluções implementadas

Durante o desenvolvimento, foram identificados problemas e desafios técnicos que exigiram investigação, ajustes e validação.

| Problema identificado | Solução implementada |
|---|---|
| Registros duplicados na tabela de produtos | Investigação dos identificadores e correção da carga, preservando a unicidade de `product_id`. |
| Valores nulos em campos de datas | Auditoria dos registros e análise do impacto nas regras de negócio. |
| Inconsistências cronológicas entre datas | Investigação das diferenças entre compra, aprovação, envio e entrega. |
| Divergência no cálculo de atraso entre Python e SQL Server | Padronização do cálculo utilizando diferença exata em segundos convertida para dias. |
| Diferença na precisão dos indicadores de atraso | Aumento da precisão da coluna `dias_atraso_exato`, evitando arredondamentos prematuros. |
| Divergência entre o total de pedidos do insight e o KPI principal | Substituição da medida específica por categoria pela medida geral de pedidos. |
| Problemas de atualização de campos no Power BI | Atualização da view e revisão das medidas DAX dependentes das colunas utilizadas. |
| Diferenças de formatação entre indicadores | Padronização das unidades e casas decimais nos cartões e insights. |

## 📊 Principais indicadores

| Indicador | Resultado |
|---|---:|
| Total de pedidos | 99.441 |
| Faturamento total | R$ 13.591.643,70 |
| Entregas no prazo | 91,89% |
| Taxa de atraso | 8,11% |
| Tempo médio de entrega | 12,5 dias |
| Atraso médio | 9,55 dias |


*Os indicadores de entrega consideram 96.470 pedidos entregues com datas válidas.*

## 📈 Dashboard — Power BI

O dashboard foi desenvolvido para oferecer uma visão gerencial do desempenho logístico, permitindo acompanhar indicadores e identificar oportunidades de melhoria.

Principais funcionalidades:

- Indicadores de desempenho (KPIs).
- Evolução mensal de pedidos e faturamento.
- Pedidos por categoria.
- Comparativo de entregas realizadas com a meta de 95%.
- Faturamento por categoria.
- Desempenho por região e estado.
- Filtros por ano, estado e status do pedido.
- Insights dinâmicos para acompanhamento operacional.

![Dashboard Logística Olist](imagens/Dashboard_Logistica.png)

## ✅ Validação dos indicadores

Os principais indicadores foram comparados entre Python e SQL Server, apresentando resultados consistentes:

| Indicador | Python | SQL Server |
|---|---:|---:|
| Entregas válidas | 96.470 | 96.470 |
| Pedidos atrasados | 7.826 | 7.826 |
| Taxa de atraso | 8,11% | 8,11% |
| Atraso médio | 9,55 dias | 9,55 dias |
| Maior atraso | 188,98 dias | 188,98 dias |

Os resultados também foram conferidos no Power BI, garantindo consistência entre as ferramentas e confiabilidade dos principais indicadores apresentados.

## 📁 Estrutura do projeto

```text
Projeto_Logistica_Olist/
│
├── dados/
├── excel/
├── imagens/
│   └── Dashboard_Logistica.png
├── power bi/
│   └── Logistica_OlistBI.pbix
├── python/
│   ├── auditoria_qualidadee_olist.py
│   └── pipeline_carga_sqlserver.py
├── relatorios_auditoria/
│   └── indicadores_logistica.csv
├── sql/
│   ├── criacao_banco_e_indicadores.sql
│   ├── vw_logistica_itens.sql
│   ├── vw_logistica_pedidos.sql
│   └── vw_logistica_produtos.sql
│
├── .env.example
├── .gitignore
└── README.md
```

## 📚 Fonte dos dados

**Brazilian E-Commerce Public Dataset by Olist**

Disponível no Kaggle:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## 💡 Competências desenvolvidas

- Análise exploratória de dados.
- Manipulação e tratamento com Pandas.
- Auditoria e qualidade de dados.
- SQL e modelagem analítica.
- Integração Python com SQL Server.
- Construção de pipelines de dados.
- Modelagem de dados e DAX.
- Desenvolvimento de dashboards e KPIs.
- Validação de indicadores e regras de negócio.

---


