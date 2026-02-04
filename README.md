# 📊 API e Dashboard de Despesas da ANS

Este projeto é uma aplicação **full-stack** desenvolvida como parte de um **teste técnico para estágio**.  
Ele consome dados públicos da **ANS (Agência Nacional de Saúde Suplementar)** e apresenta informações consolidadas sobre **operadoras de planos de saúde e despesas por UF**.

---

## 🖥️ Visão Geral

| Backend | Frontend | Banco de Dados |
|---------|---------|----------------|
| FastAPI | Vue 3 + Chart.js | PostgreSQL |
| Endpoints REST para operadoras, despesas e estatísticas | Tabela paginada, busca e gráficos interativos | Tabelas para operadoras, despesas consolidadas e agregadas |

!![alt text](image.png)

---

## 🚀 Funcionalidades

### Backend
- Listar operadoras com paginação (`/operadoras`)
- Detalhes de uma operadora (`/operadoras/{reg_ans}`)
- Histórico de despesas de uma operadora (`/operadoras/{reg_ans}/despesas`)
- Estatísticas agregadas:
  - Total de despesas por UF (`/estatisticas/por-uf`)
  - Total, média e top 5 operadoras (`/estatisticas`)

### Frontend
- Tabela de operadoras com **paginação** e **busca**
- Página de detalhes da operadora com histórico de despesas
- Gráfico de despesas por UF (Bar Chart)
- Feedback visual para **loading**, **erros** e **nenhum resultado encontrado**

---

## 🛠 Tecnologias

- **Backend**: Python 3.12, FastAPI, pandas, SQLAlchemy
- **Frontend**: Vue 3, Pinia (gerenciamento de estado), vue-chartjs / Chart.js
- **Banco de dados**: PostgreSQL 10+
- **Testes de API**: Postman

---

## 💻 Instalação

### Backend

```bash
git clone https://github.com/seu-usuario/ans-dashboard.git
cd ans-dashboard/backend

python3 -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
Configure o PostgreSQL:

Crie o banco ans_db

Atualize database.py se necessário com usuário, senha e host

Importe os CSVs (operadoras, despesas consolidadas e agregadas)

Execute o servidor:

uvicorn main:app --reload
A API estará disponível em: http://127.0.0.1:8000

Frontend
cd ../frontend
npm install
npm run dev
O frontend estará disponível em: http://localhost:5173

📂 Estrutura do Projeto
ans-dashboard/
├─ backend/
│  ├─ main.py
│  ├─ routes/
│  │  ├─ operadoras.py
│  │  └─ estatisticas.py
│  ├─ database.py
│  └─ queries.sql
├─ frontend/
│  ├─ src/
│  │  ├─ components/
│  │  │  ├─ OperadorasTable.vue
│  │  │  └─ OperadoraDetalhe.vue
│  │  ├─ services/
│  │  │  └─ api.js
│  │  └─ App.vue
├─ README.md
└─ requirements.txt
⚡ Endpoints da API
Método	Rota	Descrição
GET	/operadoras	Lista operadoras com paginação (page, limit)
GET	/operadoras/{reg_ans}	Retorna detalhes da operadora
GET	/operadoras/{reg_ans}/despesas	Histórico de despesas da operadora
GET	/estatisticas/por-uf	Total de despesas por UF
GET	/estatisticas	Total, média e top 5 operadoras
⚖️ Trade-offs Técnicos
Paginação: Offset-based (simples e eficiente para quantidade moderada de dados)

Busca: Inicialmente local no frontend; pode ser migrada para backend para grandes volumes

Pandas: Facilita transformação de dados e conversão de tipos para JSON

Frontend: Renderiza apenas a página atual para melhorar performance

🔧 Observações
Certifique-se de que o PostgreSQL está rodando com as tabelas populadas

Inicie o backend antes do frontend para que as chamadas de API funcionem corretamente

Todos os gráficos e tabelas são dinâmicos e refletem os dados do banco
# task_test_ans
