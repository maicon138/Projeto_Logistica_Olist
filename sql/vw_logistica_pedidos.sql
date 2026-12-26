CREATE OR ALTER VIEW dbo.vw_logistica_pedidos AS

WITH itens_por_pedido AS (
    SELECT
        order_id,
        COUNT(*) AS quantidade_itens,
        SUM(price) AS valor_produtos,
        SUM(freight_value) AS valor_frete
    FROM dbo.stg_order_items
    GROUP BY order_id
)

SELECT
    o.order_id,
    o.customer_id,

    c.customer_city,
    c.customer_state,

    o.order_status,

    o.order_purchase_timestamp,
    o.order_approved_at,
    o.order_delivered_carrier_date,
    o.order_delivered_customer_date,
    o.order_estimated_delivery_date,

    i.quantidade_itens,
    i.valor_produtos,
    i.valor_frete,

    CASE
        WHEN o.order_status = 'delivered'
        THEN DATEDIFF(
            DAY,
            o.order_purchase_timestamp,
            o.order_delivered_customer_date
        )
    END AS dias_ate_entrega,

    CASE
        WHEN o.order_status = 'delivered'
        THEN DATEDIFF(
            DAY,
            o.order_estimated_delivery_date,
            o.order_delivered_customer_date
        )
    END AS dias_atraso,

    CASE
        WHEN o.order_status <> 'delivered' THEN 'Não entregue'
        WHEN o.order_delivered_customer_date >
             o.order_estimated_delivery_date THEN 'Atrasado'
        ELSE 'No prazo'
    END AS situacao_entrega

FROM dbo.stg_orders o

LEFT JOIN dbo.stg_customers c
    ON o.customer_id = c.customer_id

LEFT JOIN itens_por_pedido i
    ON o.order_id = i.order_id;


	SELECT TOP 20 *
FROM dbo.vw_logistica_pedidos;

SELECT
    COUNT(*) AS total_registros,
    COUNT(DISTINCT order_id) AS pedidos_distintos
FROM dbo.vw_logistica_pedidos;