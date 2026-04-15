from django.db import models

MESES_CHOICES = [
    (1, "Janeiro"),
    (2, "Fevereiro"),
    (3, "Março"),
    (4, "Abril"),
    (5, "Maio"),
    (6, "Junho"),
    (7, "Julho"),
    (8, "Agosto"),
    (9, "Setembro"),
    (10, "Outubro"),
    (11, "Novembro"),
    (12, "Dezembro"),
]


class VendaMensal(models.Model):
    ano = models.IntegerField(verbose_name="Ano")
    mes = models.IntegerField(choices=MESES_CHOICES, verbose_name="Mês")
    total_vendas = models.DecimalField(
        max_digits=14, decimal_places=2, verbose_name="Total de Vendas (R$)"
    )
    numero_pedidos = models.IntegerField(verbose_name="Número de Pedidos")
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Venda Mensal"
        verbose_name_plural = "Vendas Mensais"
        unique_together = ["ano", "mes"]
        ordering = ["ano", "mes"]

    def __str__(self):
        return f"{self.get_mes_display()} {self.ano} — R$ {self.total_vendas:,.2f}"


class Categoria(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    total_vendas = models.DecimalField(
        max_digits=14, decimal_places=2, verbose_name="Total de Vendas (R$)"
    )
    numero_produtos = models.IntegerField(verbose_name="Número de Produtos")
    cor = models.CharField(max_length=20, verbose_name="Cor (hex)")
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["-total_vendas"]

    def __str__(self):
        return self.nome


class ProdutoTop(models.Model):
    nome = models.CharField(max_length=200, verbose_name="Nome do Produto")
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        verbose_name="Categoria",
        related_name="produtos",
    )
    quantidade_vendida = models.IntegerField(verbose_name="Quantidade Vendida")
    receita_total = models.DecimalField(
        max_digits=14, decimal_places=2, verbose_name="Receita Total (R$)"
    )
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Produto Top"
        verbose_name_plural = "Produtos Top"
        ordering = ["-receita_total"]

    def __str__(self):
        return self.nome


class KPI(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome")
    valor = models.CharField(max_length=50, verbose_name="Valor Formatado")
    variacao = models.DecimalField(
        max_digits=6, decimal_places=1, verbose_name="Variação (%)"
    )
    icone = models.CharField(max_length=50, verbose_name="Ícone (identificador)")
    cor = models.CharField(max_length=20, verbose_name="Cor (nome Tailwind)")
    ordem = models.IntegerField(default=0, verbose_name="Ordem de exibição")
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "KPI"
        verbose_name_plural = "KPIs"
        ordering = ["ordem"]

    def __str__(self):
        return f"{self.nome}: {self.valor}"
