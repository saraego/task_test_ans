from fastapi import APIRouter, HTTPException, Query
from database import engine
import pandas as pd

router = APIRouter()

# Lista todas as operadoras com paginação opcional
@router.get("/")
def listar_operadoras(page: int = Query(1, ge=1), limit: int = Query(10, ge=1)):
    offset = (page - 1) * limit
    query = f"""
    SELECT reg_ans, razao_social, uf
    FROM operadoras
    ORDER BY reg_ans
    LIMIT {limit} OFFSET {offset}
    """
    df = pd.read_sql(query, engine)
    total = pd.read_sql("SELECT COUNT(*) AS total FROM operadoras", engine)["total"][0]

    return {
        "data": df.to_dict(orient="records"),
        "total": int(total),  # <-- conversão aqui
        "page": int(page),
        "limit": int(limit)
    }

# Detalhes de uma operadora específica
@router.get("/{reg_ans}")
def detalhes_operadora(reg_ans: int):
    query = f"""
    SELECT reg_ans, razao_social, uf, modalidade
    FROM operadoras
    WHERE reg_ans = {reg_ans}
    """
    df = pd.read_sql(query, engine)
    if df.empty:
        raise HTTPException(status_code=404, detail="Operadora não encontrada")
    return df.to_dict(orient="records")[0]

# Histórico de despesas de uma operadora
@router.get("/{reg_ans}/despesas")
def historico_despesas(reg_ans: int):
    query = f"""
    SELECT ano, trimestre, valor_despesa
    FROM despesas
    WHERE reg_ans = {reg_ans}
    ORDER BY ano, trimestre
    """
    df = pd.read_sql(query, engine)
    if df.empty:
        raise HTTPException(status_code=404, detail="Nenhuma despesa encontrada para esta operadora")
    return df.to_dict(orient="records")
