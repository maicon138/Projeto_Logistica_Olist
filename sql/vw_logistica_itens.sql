use DB_Logistica_Olist


CREATE OR ALTER VIEW dbo.vw_logistica_itens AS

SELECT
    oi.order_id,
    oi.order_item_id,
    oi.product_id,
    p.product_category_name AS categoria,

    CAST(o.order_purchase_timestamp AS DATE) AS DataCompra,

    o.order_status,
    c.customer_state,
    c.customer_city,

    oi.price,
    oi.freight_value

FROM dbo.stg_order_items oi

LEFT JOIN dbo.stg_orders o
    ON oi.order_id = o.order_id

LEFT JOIN dbo.stg_products p
    ON oi.product_id = p.product_id

LEFT JOIN dbo.stg_customers c
    ON o.customer_id = c.customer_id;


