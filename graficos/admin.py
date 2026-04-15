from django.contrib import admin

from .models import KPI, Categoria, ProdutoTop, VendaMensal


@admin.register(VendaMensal)
class VendaMensalAdmin(admin.ModelAdmin):
    list_display = ["ano", "mes", "total_vendas", "numero_pedidos", "criado_em"]
    list_filter = ["ano", "mes"]
    search_fields = ["ano"]
    ordering = ["-ano", "-mes"]


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nome", "total_vendas", "numero_produtos", "cor"]
    search_fields = ["nome"]
    ordering = ["-total_vendas"]


@admin.register(ProdutoTop)
class ProdutoTopAdmin(admin.ModelAdmin):
    list_display = [
        "nome",
        "categoria",
        "quantidade_vendida",
        "receita_total",
        "criado_em",
    ]
    list_filter = ["categoria"]
    search_fields = ["nome"]
    ordering = ["-receita_total"]


@admin.register(KPI)
class KPIAdmin(admin.ModelAdmin):
    list_display = ["nome", "valor", "variacao", "icone", "cor", "ordem"]
    list_filter = ["cor"]
    search_fields = ["nome"]
    ordering = ["ordem"]
