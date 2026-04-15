import json

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import KPI, Categoria, ProdutoTop, VendaMensal

NOMES_MESES = [
    "Jan",
    "Fev",
    "Mar",
    "Abr",
    "Mai",
    "Jun",
    "Jul",
    "Ago",
    "Set",
    "Out",
    "Nov",
    "Dez",
]


@login_required
def dashboard(request):
    # Vendas mensais 2025
    vendas = VendaMensal.objects.filter(ano=2025).order_by("mes")
    labels_meses = [NOMES_MESES[v.mes - 1] for v in vendas]
    dados_receita = [float(v.total_vendas) for v in vendas]
    dados_pedidos = [v.numero_pedidos for v in vendas]

    # Categorias
    categorias = Categoria.objects.all()
    labels_categorias = [c.nome for c in categorias]
    dados_categorias = [float(c.total_vendas) for c in categorias]
    cores_categorias = [c.cor for c in categorias]

    # Top 8 produtos por receita
    produtos_top = ProdutoTop.objects.order_by("-receita_total")[:8]
    labels_produtos = [p.nome for p in produtos_top]
    dados_produtos = [float(p.receita_total) for p in produtos_top]
    cores_produtos = [p.categoria.cor for p in produtos_top]

    # KPIs
    kpis = KPI.objects.order_by("ordem")

    # Totais gerais
    total_pedidos = sum(dados_pedidos)
    ultima_venda = vendas.last()

    context = {
        "titulo": "Análise de Dados",
        "kpis": kpis,
        "ultima_venda": ultima_venda,
        "total_pedidos": total_pedidos,
        "total_categorias": categorias.count(),
        "total_produtos": ProdutoTop.objects.count(),
        "produtos_top": produtos_top,
        # JSON para Chart.js
        "labels_meses": json.dumps(labels_meses),
        "dados_receita": json.dumps(dados_receita),
        "dados_pedidos": json.dumps(dados_pedidos),
        "labels_categorias": json.dumps(labels_categorias),
        "dados_categorias": json.dumps(dados_categorias),
        "cores_categorias": json.dumps(cores_categorias),
        "labels_produtos": json.dumps(labels_produtos),
        "dados_produtos": json.dumps(dados_produtos),
        "cores_produtos": json.dumps(cores_produtos),
        "sem_dados": not vendas.exists(),
    }
    return render(request, "graficos/dashboard.html", context)
