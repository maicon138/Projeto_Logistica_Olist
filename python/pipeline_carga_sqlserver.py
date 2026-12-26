
import os
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# ============================================================
# PIPELINE DE CARGA - SQL SERVER / OLIST
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
PASTA_DADOS = BASE_DIR / "dados"
PASTA_RELATORIOS = BASE_DIR / "relatorios_auditoria"

# CONFIGURAÇÕES DE CONEXÃO
SERVIDOR = os.getenv("SQL_SERVER")
BANCO = os.getenv("SQL_DATABASE", "DB_Logistica_Olist")
DRIVER = os.getenv(
    "SQL_DRIVER",
    "ODBC Driver 17 for SQL Server"
)

# SEGURANÇA
EXECUTAR_CARGA = False


def criar_engine():

    if not SERVIDOR:
        raise ValueError(
            "Variável SQL_SERVER não configurada. "
            "Configure o servidor nas variáveis de ambiente."
        )

    parametros = quote_plus(
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVIDOR};"
        f"DATABASE={BANCO};"
        "Trusted_Connection=yes;"
    )

    return create_engine(
        f"mssql+pyodbc:///?odbc_connect={parametros}",
        fast_executemany=True,
    )


def carregar_csv(engine, arquivo, tabela, chunksize=1000):

    caminho = PASTA_DADOS / arquivo

    if not caminho.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {caminho}"
        )

    df = pd.read_csv(caminho)

    # Converter datas de pedidos
    if tabela == "stg_orders":

        colunas_data = [
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date",
        ]

        for coluna in colunas_data:
            df[coluna] = pd.to_datetime(
                df[coluna],
                errors="coerce"
            )

    # Converter datas de avaliações
    if tabela == "stg_order_reviews":

        colunas_data = [
            "review_creation_date",
            "review_answer_timestamp",
        ]

        for coluna in colunas_data:
            df[coluna] = pd.to_datetime(
                df[coluna],
                errors="coerce"
            )

    print(f"\nIniciando carga: {tabela}")
    print("Registros no arquivo:", len(df))

    resultado = df.to_sql(
        name=tabela,
        con=engine,
        schema="dbo",
        if_exists="append",
        index=False,
        chunksize=chunksize,
    )

    print(
        f"Carga de {tabela} concluída. Retorno:",
        resultado
    )


def carregar_indicadores(engine):

    caminho = (
        PASTA_RELATORIOS /
        "indicadores_logistica.csv"
    )

    if not caminho.exists():

        print(
            "\nArquivo de indicadores não encontrado. "
            "Execute primeiro auditoria_qualidadee_olist.py."
        )
        return

    indicadores = pd.read_csv(caminho)

    print(
        "\nEnviando indicadores para "
        "dbo.indicadores_logistica"
    )

    indicadores.to_sql(
        name="indicadores_logistica",
        con=engine,
        schema="dbo",
        if_exists="append",
        index=False,
    )

    print("Indicadores enviados com sucesso!")


def main():

    if not EXECUTAR_CARGA:

        print("CARGA BLOQUEADA POR SEGURANÇA.")
        print(
            "Revise EXECUTAR_CARGA antes de executar."
        )
        print(
            "A carga usa append e pode duplicar dados "
            "se as tabelas já estiverem preenchidas."
        )
        return

    engine = criar_engine()

    try:

        with engine.connect() as conexao:
            conexao.exec_driver_sql("SELECT 1")

        print(
            "Conexão com SQL Server realizada com sucesso!"
        )

        cargas = [
            ("olist_orders_dataset.csv", "stg_orders", 5000),
            ("olist_order_items_dataset.csv", "stg_order_items", 1000),
            ("olist_customers_dataset.csv", "stg_customers", 1000),
            ("olist_sellers_dataset.csv", "stg_sellers", 1000),
            ("olist_products_dataset.csv", "stg_products", 1000),
            ("olist_order_reviews_dataset.csv", "stg_order_reviews", 1000),
        ]

        for arquivo, tabela, chunksize in cargas:

            carregar_csv(
                engine,
                arquivo,
                tabela,
                chunksize
            )

        carregar_indicadores(engine)

        print("\nPIPELINE FINALIZADO!")

    except Exception as erro:

        print("\nERRO DURANTE O PIPELINE:")
        print(repr(erro))
        raise

    finally:

        engine.dispose()


if __name__ == "__main__":
    main()
