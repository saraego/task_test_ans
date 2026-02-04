SELECT
    o.uf,
    SUM(d.valor_despesa) AS total_despesas
FROM despesas d
JOIN operadoras o ON o.reg_ans = d.reg_ans
GROUP BY o.uf
ORDER BY total_despesas DESC;




SELECT
    o.razao_social,
    AVG(d.valor_despesa) AS media,
    STDDEV(d.valor_despesa) AS desvio_padrao
FROM despesas d
JOIN operadoras o ON o.reg_ans = d.reg_ans
GROUP BY o.razao_social;




WITH media_geral AS (
    SELECT AVG(valor_despesa) AS media
    FROM despesas
)
SELECT
    o.razao_social,
    SUM(d.valor_despesa) AS total
FROM despesas d
JOIN operadoras o ON o.reg_ans = d.reg_ans
GROUP BY o.razao_social
HAVING SUM(d.valor_despesa) > (SELECT media FROM media_geral)
ORDER BY total DESC;




WITH despesas_trimestre AS (
    SELECT
        reg_ans,
        ano,
        trimestre,
        SUM(valor_despesa) AS total
    FROM despesas
    GROUP BY reg_ans, ano, trimestre
),
crescimento AS (
    SELECT
        d1.reg_ans,
        d1.total - d2.total AS crescimento
    FROM despesas_trimestre d1
    JOIN despesas_trimestre d2
      ON d1.reg_ans = d2.reg_ans
     AND (d1.ano, d1.trimestre) > (d2.ano, d2.trimestre)
)
SELECT
    o.razao_social,
    MAX(c.crescimento) AS crescimento
FROM crescimento c
JOIN operadoras o ON o.reg_ans = c.reg_ans
GROUP BY o.razao_social
ORDER BY crescimento DESC
LIMIT 5;
