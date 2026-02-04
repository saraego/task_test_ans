import pandas as pd
from pathlib import Path

INPUT = Path("data/processed/consolidado_bruto.csv")
OUTPUT = Path("data/processed/consolidado_validado.csv")

def extrair_ano_trimestre(data):
    data = pd.to_datetime(data, errors="coerce")
    return data.dt.year, data.dt.quarter

def main():
    df = pd.read_csv(INPUT)

    # padronização
    df.columns = df.columns.str.strip()

    # conversões
    df["VL_SALDO_FINAL"] = pd.to_numeric(df["VL_SALDO_FINAL"], errors="coerce")
    df["DATA"] = pd.to_datetime(df["DATA"], errors="coerce")

    # cria ano e trimestre
    df["ano"] = df["DATA"].dt.year
    df["trimestre"] = df["DATA"].dt.quarter

    # validações básicas
    df = df[
        df["REG_ANS"].notna() &
        (df["VL_SALDO_FINAL"] > 0)
    ]

    # seleção final
    df_final = df[[
        "REG_ANS",
        "ano",
        "trimestre",
        "VL_SALDO_FINAL"
    ]].rename(columns={
        "REG_ANS": "reg_ans",
        "VL_SALDO_FINAL": "valor_despesa"
    })

    df_final.to_csv(OUTPUT, index=False)
    print("Arquivo consolidado_validado.csv gerado com sucesso")

if __name__ == "__main__":
    main()
