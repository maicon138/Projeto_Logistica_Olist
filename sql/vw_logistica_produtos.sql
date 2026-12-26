-- Índice para relacionamento com pedidos
CREATE NONCLUSTERED INDEX IX_stg_orders_order_id
ON dbo.stg_orders (order_id);

-- Índice para relacionamento com itens
CREATE NONCLUSTERED INDEX IX_stg_order_items_order_id
ON dbo.stg_order_items (order_id);

-- Índice para relacionamento com produtos
CREATE NONCLUSTERED INDEX IX_stg_products_product_id
ON dbo.stg_products (product_id);

CREATE OR ALTER VIEW dbo.vw_logistica_produtos AS

WITH vendas_produtos AS (

    SELECT
        oi.product_id,
        p.product_category_name AS categoria,

        COUNT(DISTINCT oi.order_id) AS total_pedidos,
        COUNT(*) AS quantidade_itens,

        SUM(oi.price) AS faturamento,
        SUM(oi.freight_value) AS valor_frete,

        AVG(oi.price) AS preco_medio,

        SUM(
            CASE
                WHEN o.order_status = 'delivered' THEN 1
                ELSE 0
            END
        ) AS itens_entregues

    FROM dbo.stg_order_items oi

    LEFT JOIN dbo.stg_products p
        ON oi.product_id = p.product_id

    LEFT JOIN dbo.stg_orders o
        ON oi.order_id = o.order_id

    GROUP BY
        oi.product_id,
        p.product_category_name
)

SELECT
    *,

    RANK() OVER (
        ORDER BY faturamento DESC
    ) AS ranking_faturamento,

    ROUND(
        valor_frete * 100.0 /
        NULLIF(faturamento, 0),
        2
    ) AS frete_sobre_vendas_pct

FROM vendas_produtos;

SELECT TOP 20 *
FROM dbo.vw_logistica_produtos
ORDER BY faturamento DESC;