import pandas as pd
from sqlalchemy import create_engine

DB_URL = "postgresql://postgres:root@localhost:5432/ans_db"


def main():
    engine = create_engine(DB_URL)

    df = pd.read_csv("data/processed/consolidado_enriquecido.csv")

    df_operadoras = df[["reg_ans", "cnpj", "razao_social", "uf"]].drop_duplicates()
    df_despesas = df[["reg_ans", "ano", "trimestre", "valor_despesa"]]

    df_operadoras.to_sql("operadoras", engine, if_exists="append", index=False)
    df_despesas.to_sql("despesas", engine, if_exists="append", index=False)

    print("Dados carregados no banco com sucesso")

if __name__ == "__main__":
    main()
