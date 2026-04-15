# DataViz — Dashboard de Gráficos com Chart.js

Projeto Django com dashboard interativo de análise de dados, utilizando Chart.js para visualização de gráficos, Tailwind CSS para estilização e Alpine.js para interatividade.

---

## Stack

| Tecnologia | Versão |
|---|---|
| Python | 3.12+ |
| Django | 6.0 |
| Chart.js | 4.4.4 (CDN) |
| Tailwind CSS | CDN |
| Alpine.js | 3.14 (CDN) |
| Banco de dados | SQLite (dev) |

---

## Funcionalidades

- Autenticação completa (login, logout, recuperação de senha)
- Dashboard com KPIs dinâmicos vindos do banco de dados
- 5 gráficos interativos com Chart.js:
  - **Receita Mensal** — linha com área gradiente
  - **Vendas por Categoria** — barras verticais
  - **Distribuição de Receita** — doughnut
  - **Top 8 Produtos** — barras horizontais
  - **Volume de Pedidos** — linha com área
- Tabela detalhada dos produtos mais rentáveis
- Sidebar recolhível com Alpine.js
- Painel administrativo Django

---

## Instalação

### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd "grafico com chart.js"
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

```bash
cp .env.example .env
```

Edite o `.env` e defina um `SECRET_KEY` seguro para produção.

### 5. Execute as migrações

```bash
python manage.py migrate
```

### 6. Popule o banco com dados de demonstração

```bash
python manage.py seed_data
```

### 7. Crie um superusuário

```bash
python manage.py createsuperuser
```

### 8. Inicie o servidor

```bash
python manage.py runserver
```

Acesse **http://127.0.0.1:8000/**

---

## Estrutura do Projeto

```
grafico com chart.js/
├── grafico_projeto/        ← configurações Django
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/               ← autenticação (login, logout, reset de senha)
├── pagina_inicial/         ← dashboard principal
├── graficos/               ← app de gráficos e dados
│   ├── models.py           ← VendaMensal, Categoria, ProdutoTop, KPI
│   ├── views.py            ← lógica + serialização JSON para Chart.js
│   ├── admin.py            ← painel administrativo
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py ← comando para popular dados fictícios
│   └── static/graficos/
│       ├── css/graficos.css
│       └── js/graficos.js  ← inicialização dos 5 gráficos
│
├── templates/
│   ├── base.html
│   ├── base_dashboard.html
│   ├── accounts/
│   └── graficos/
│       └── dashboard.html
│
├── static/
│   ├── css/global.css
│   └── js/global.js
│
├── .env                    ← NÃO commitar
├── .env.example
├── requirements.txt
└── manage.py
```

---

## Rotas

| URL | Descrição |
|---|---|
| `/` | Dashboard com KPIs |
| `/graficos/` | Página com todos os gráficos |
| `/accounts/login/` | Login |
| `/accounts/logout/` | Logout |
| `/accounts/password-reset/` | Recuperação de senha |
| `/admin/` | Painel Django Admin |

---

## Modelos de Dados

| Model | Descrição |
|---|---|
| `VendaMensal` | Receita e pedidos por mês/ano |
| `Categoria` | Categorias de produtos com totais |
| `ProdutoTop` | Produtos com melhor desempenho |
| `KPI` | Indicadores-chave exibidos nos cards |

---

## Comandos Úteis

```bash
# Popular banco com dados fictícios
python manage.py seed_data

# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Coletar arquivos estáticos (produção)
python manage.py collectstatic

# Verificar erros de configuração
python manage.py check
```

---

## Arquivos que não devem ser commitados

- `.env`
- `db.sqlite3`
- `staticfiles/`
- `venv/`
- `__pycache__/`
