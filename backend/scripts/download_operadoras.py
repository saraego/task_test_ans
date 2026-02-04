import requests
from pathlib import Path

URL = "https://dadosabertos.ans.gov.br/FTP/PDA/operadoras_de_plano_de_saude_ativas/Relatorio_cadop.csv"
DESTINO = Path("data/raw")

DESTINO.mkdir(parents=True, exist_ok=True)

def main():
    resp = requests.get(URL)
    resp.raise_for_status()

    arquivo = DESTINO / "operadoras_ativas.csv"
    arquivo.write_bytes(resp.content)

    print("Cadastro de operadoras ativas baixado com sucesso")

if __name__ == "__main__":
    main()
