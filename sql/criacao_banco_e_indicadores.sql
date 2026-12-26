CREATE Database DB_Logistica_Olist;

---SELECIONAR O BANCO

use DB_Logistica_Olist

-- CRIAR TABELA E INDICADORES
CREATE TABLE dbo.indicadores_logistica(
	total_entregues INT NOT NULL,
	total_atrasados INT NOT NULL,
	taxa_atraso DECIMAL(5,2),
	media_dias_atraso DECIMAL(10,2) not null,
	maior_atraso_dias DECIMAL(10,2) NOT NULL
)
GO


-- Isso mostrará as colunas e seus tipos de dados.


SELECT *
	FROM indicadores_logistica