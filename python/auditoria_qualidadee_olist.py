
import pandas as pd
from pathlib import Path

# ============================================================
# AUDITORIA DE QUALIDADE - OLIST
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
PASTA_DADOS = BASE_DIR / "dados"
PASTA_RELATORIOS = BASE_DIR / "relatorios_auditoria"

PASTA_RELATORIOS.mkdir(parents=True, exist_ok=True)

# Carregar arquivos necessários para a auditoria
df_orders = pd.read_csv(PASTA_DADOS / "olist_orders_dataset.csv")
df_items = pd.read_csv(PASTA_DADOS / "olist_order_items_dataset.csv")

print("AUDITORIA INICIAL - OLIST")
print("\nTabela de pedidos:")
print("Total de registros:", len(df_orders))
print("Total de colunas:", len(df_orders.columns))

print("\nTabela de itens:")
print("Total de registros:", len(df_items))
print("Total de colunas:", len(df_items.columns))


def auditar_dados(df, nome_tabela):
    print(f"\nAUDITORIA: {nome_tabela}")
    print("-" * 50)

    for coluna in df.columns:
        nulos = df[coluna].isna().sum()
        vazios = (
            df[coluna].astype("string").str.strip().eq("").sum()
        )
        print(f"\nColuna: {coluna}")
        print(f"Nulos: {nulos}")
        print(f"Vazios: {vazios}")

    print("\nANÁLISE DE DUPLICADOS")
    print("-" * 50)

    duplicados_completos = df.duplicated().sum()
    print("Registros completamente duplicados:", duplicados_completos)

    if "order_id" in df.columns:
        duplicados_order_id = df["order_id"].duplicated().sum()
        print("Order IDs duplicados:", duplicados_order_id)


# Auditoria geral
auditar_dados(df_orders, "ORDERS")

print("\nAUDITORIA DE CHAVE - ORDER_ITEMS")
print("-" * 50)

duplicados_itens = df_items.duplicated(
    subset=["order_id", "order_item_id"]
).sum()
print("Duplicados na chave composta:", duplicados_itens)

auditar_dados(df_items, "ORDER_ITEMS")

# Auditoria financeira
print("\nAUDITORIA FINANCEIRA - ORDER_ITEMS")
print("-" * 50)
print("Preços negativos:", (df_items["price"] < 0).sum())
print("Preços zerados:", (df_items["price"] == 0).sum())
print("Fretes negativos:", (df_items["freight_value"] < 0).sum())
print("Fretes zerados:", (df_items["freight_value"] == 0).sum())

# Auditoria cronológica
print("\nAUDITORIA CRONOLÓGICA - ORDERS")
print("-" * 50)

colunas_data = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]

for coluna in colunas_data:
    df_orders[coluna] = pd.to_datetime(df_orders[coluna], errors="coerce")

print("Conversão das datas concluída!")

aprovacao_antes_compra = (
    df_orders["order_approved_at"] < df_orders["order_purchase_timestamp"]
)
print("\nPedidos aprovados antes da compra:", aprovacao_antes_compra.sum())

envio_antes_aprovacao = (
    df_orders["order_delivered_carrier_date"] < df_orders["order_approved_at"]
)
print(
    "Pedidos enviados antes da aprovação:",
    envio_antes_aprovacao.sum()
)

inconsistencias_envio = df_orders.loc[envio_antes_aprovacao]
print("\nEXEMPLOS DE DATAS INCONSISTENTES")
print("-" * 50)
print(
    inconsistencias_envio[
        [
            "order_id",
            "order_status",
            "order_approved_at",
            "order_delivered_carrier_date",
        ]
    ].head(10).to_string(index=False)
)

print("\nINCONSISTÊNCIAS POR STATUS")
print("-" * 50)
print(inconsistencias_envio["order_status"].value_counts())

diferenca_horas = (
    inconsistencias_envio["order_approved_at"]
    - inconsistencias_envio["order_delivered_carrier_date"]
).dt.total_seconds() / 3600

print("\nDIFERENÇA ENTRE ENVIO E APROVAÇÃO")
print("Média de horas:", round(diferenca_horas.mean(), 2))
print("Maior diferença em horas:", round(diferenca_horas.max(), 2))

entrega_antes_envio = (
    df_orders["order_delivered_customer_date"]
    < df_orders["order_delivered_carrier_date"]
)
print("\nEntregas anteriores ao envio:", entrega_antes_envio.sum())

inconsistencias_entrega = df_orders.loc[entrega_antes_envio]
print("\nEXEMPLOS DE ENTREGA ANTES DO ENVIO")
print(
    inconsistencias_entrega[
        [
            "order_id",
            "order_status",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
        ]
    ].to_string(index=False)
)

# ============================================================
# AUDITORIA DE ATRASOS
# ============================================================

print("\nAUDITORIA DE ATRASOS")
print("-" * 50)

# Mesmo critério utilizado no SQL Server:
# somente pedidos delivered com as duas datas preenchidas

pedidos_entregues = df_orders.loc[
    (df_orders["order_status"] == "delivered")
    & (df_orders["order_delivered_customer_date"].notna())
    & (df_orders["order_estimated_delivery_date"].notna())
].copy()

atrasos_entregues = (
    pedidos_entregues["order_delivered_customer_date"]
    > pedidos_entregues["order_estimated_delivery_date"]
)

total_entregues = len(pedidos_entregues)
total_atrasados = int(atrasos_entregues.sum())

taxa_atraso = (
    total_atrasados / total_entregues * 100
    if total_entregues > 0
    else 0
)

print("Total de pedidos entregues:", total_entregues)
print("Total de pedidos entregues com atraso:", total_atrasados)
print("Taxa de atraso:", round(taxa_atraso, 2), "%")

# Análise de tempo de atraso
print("\nANÁLISE DE TEMPO DE ATRASO")
print("-" * 50)

dias_atraso = (
    pedidos_entregues.loc[
        atrasos_entregues,
        "order_delivered_customer_date"
    ]
    - pedidos_entregues.loc[
        atrasos_entregues,
        "order_estimated_delivery_date"
    ]
).dt.total_seconds() / 86400

media_dias_atraso = dias_atraso.mean()
maior_atraso_dias = dias_atraso.max()

print(
    "Média de dias de atraso:",
    round(media_dias_atraso, 2) if pd.notna(media_dias_atraso) else 0
)
print(
    "Maior atraso em dias:",
    round(maior_atraso_dias, 2) if pd.notna(maior_atraso_dias) else 0
)

# ============================================================
# EXPORTAÇÃO DOS INDICADORES
# ============================================================

indicadores = pd.DataFrame({
    "total_entregues": [total_entregues],
    "total_atrasados": [total_atrasados],
    "taxa_atraso": [round(taxa_atraso, 2)],
    "media_dias_atraso": [
        round(media_dias_atraso, 2) if pd.notna(media_dias_atraso) else 0
    ],
    "maior_atraso_dias": [
        round(maior_atraso_dias, 2) if pd.notna(maior_atraso_dias) else 0
    ],
})

indicadores.to_csv(
    PASTA_RELATORIOS / "indicadores_logistica.csv",
    index=False,
    encoding="utf-8-sig",
)

print("\nEXPORTAÇÃO CONCLUÍDA")
print(indicadores)
