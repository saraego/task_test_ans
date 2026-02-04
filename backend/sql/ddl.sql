CREATE TABLE operadoras (
    reg_ans INTEGER PRIMARY KEY,
    cnpj VARCHAR(14),
    razao_social TEXT NOT NULL,
    uf CHAR(2)
);

CREATE TABLE despesas (
    id SERIAL PRIMARY KEY,
    reg_ans INTEGER REFERENCES operadoras(reg_ans),
    ano INTEGER NOT NULL,
    trimestre INTEGER NOT NULL,
    valor_despesa NUMERIC(15,2) NOT NULL
);

CREATE INDEX idx_despesas_reg_ans ON despesas(reg_ans);
CREATE INDEX idx_despesas_ano_trim ON despesas(ano, trimestre);
CREATE INDEX idx_operadoras_uf ON operadoras(uf);
