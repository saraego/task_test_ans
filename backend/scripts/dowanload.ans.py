import requests
from pathlib import Path

BASE_URL = "https://dadosabertos.ans.gov.br/FTP/PDA/demonstracoes_contabeis/"
DESTINO = Path("data/raw")

DESTINO.mkdir(parents=True, exist_ok=True)

def baixar_arquivo(url, nome):
    resp = requests.get(url)
    resp.raise_for_status()
    with open(DESTINO / nome, "wb") as f:
        f.write(resp.content)

def main():
    arquivos = [
        "2024/1T2024.zip",
        "2023/4T2023.zip",
        "2023/3T2023.zip"
    ]

    for arq in arquivos:
        url = BASE_URL + arq
        nome = arq.replace("/", "_")
        print(f"Baixando {nome}")
        baixar_arquivo(url, nome)

if __name__ == "__main__":
    main()
