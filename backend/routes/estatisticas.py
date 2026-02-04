from fastapi import APIRouter
from database import engine
import pandas as pd

router = APIRouter()

# Total de despesas por UF (rota existente)
@router.get("/por-uf")
def despesas_por_uf():
    query = """
    SELECT o.uf, SUM(d.valor_despesa) AS total
    FROM despesas d
    JOIN operadoras o ON o.reg_ans = d.reg_ans
    GROUP BY o.uf
    ORDER BY total DESC
    """
    df = pd.read_sql(query, engine)
    return df.to_dict(orient="records")

# Estatísticas agregadas
@router.get("/")
def estatisticas_gerais():
    # Total e média
    total_query = "SELECT SUM(valor_despesa) AS total, AVG(valor_despesa) AS media FROM despesas"
    totals = pd.read_sql(total_query, engine).iloc[0]

    # Top 5 operadoras por total de despesas
    top_query = """
    SELECT o.reg_ans, o.razao_social, SUM(d.valor_despesa) AS total
    FROM despesas d
    JOIN operadoras o ON o.reg_ans = d.reg_ans
    GROUP BY o.reg_ans, o.razao_social
    ORDER BY total DESC
    LIMIT 5
    """
    top5 = pd.read_sql(top_query, engine)

    return {
        "total_despesas": float(totals["total"]),
        "media_despesas": float(totals["media"]),
        "top_5_operadoras": top5.to_dict(orient="records")
    }
