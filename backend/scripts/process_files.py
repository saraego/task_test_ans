import pandas as pd
from pathlib import Path
import zipfile

RAW = Path("data/raw")
PROCESSED = Path("data/processed")
PROCESSED.mkdir(exist_ok=True)

def extrair_zip():
    for zip_path in RAW.glob("*.zip"):
        with zipfile.ZipFile(zip_path, "r") as z:
            z.extractall(RAW)

def ler_arquivo(path):
    if path.suffix == ".csv":
        return pd.read_csv(path, sep=";", encoding="utf-8")
    if path.suffix == ".txt":
        return pd.read_table(path, sep=";", encoding="utf-8")
    if path.suffix == ".xlsx":
        return pd.read_excel(path)
    return None

def main():
    extrair_zip()

    dataframes = []

    for file in RAW.iterdir():
        df = ler_arquivo(file)
        if df is not None:
            df["fonte"] = file.name
            dataframes.append(df)

    final = pd.concat(dataframes, ignore_index=True)
    final.to_csv(PROCESSED / "consolidado_bruto.csv", index=False)

if __name__ == "__main__":
    main()
