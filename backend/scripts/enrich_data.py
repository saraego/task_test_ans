import pandas as pd
from pathlib import Path

BASE = Path("data/processed/consolidado_validado.csv")
CADASTRO = Path("data/raw/operadoras_ativas.csv")
OUTPUT = Path("data/processed/consolidado_enriquecido.csv")

def main():
    # dados financeiros
    despesas = pd.read_csv(BASE)

    # cadastro de operadoras
    operadoras = pd.read_csv(
        CADASTRO,
        sep=";",
        encoding="latin1"
    )

    # padroniza nomes das colunas
    operadoras.columns = (
        operadoras.columns
        .str.strip()
        .str.lower()
    )

    # renomeia para o padrão interno
    operadoras = operadoras.rename(columns={
        "registro_operadora": "reg_ans",
        "razao_social": "razao_social"
    })

    # colunas necessárias
    colunas = ["reg_ans", "cnpj", "razao_social", "uf"]
    faltando = set(colunas) - set(operadoras.columns)
    if faltando:
        raise ValueError(f"Colunas ausentes no cadastro: {faltando}")

    operadoras = operadoras[colunas]

    # garante tipo compatível para o join
    despesas["reg_ans"] = despesas["reg_ans"].astype(int)
    operadoras["reg_ans"] = operadoras["reg_ans"].astype(int)

    # join
    df = despesas.merge(
        operadoras,
        on="reg_ans",
        how="inner"
    )

    df.to_csv(OUTPUT, index=False)
    print("Arquivo consolidado_enriquecido.csv gerado com sucesso")

if __name__ == "__main__":
    main()