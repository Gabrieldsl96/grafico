from decimal import Decimal

from django.core.management.base import BaseCommand

from graficos.models import KPI, Categoria, ProdutoTop, VendaMensal


class Command(BaseCommand):
    help = "Popula o banco de dados com dados fictícios para demonstração"

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("Limpando dados existentes..."))
        KPI.objects.all().delete()
        ProdutoTop.objects.all().delete()
        Categoria.objects.all().delete()
        VendaMensal.objects.all().delete()

        # ── Vendas mensais 2025 ──────────────────────────────────────────
        self.stdout.write("Criando vendas mensais...")
        dados_mensais = [
            (2025, 1, "145320.50", 423),
            (2025, 2, "132180.00", 398),
            (2025, 3, "178950.75", 512),
            (2025, 4, "165430.20", 487),
            (2025, 5, "192780.00", 543),
            (2025, 6, "210450.30", 612),
            (2025, 7, "198320.60", 578),
            (2025, 8, "225670.80", 645),
            (2025, 9, "215430.40", 623),
            (2025, 10, "241890.00", 698),
            (2025, 11, "278340.50", 812),
            (2025, 12, "312450.20", 934),
        ]
        for ano, mes, total, pedidos in dados_mensais:
            VendaMensal.objects.create(
                ano=ano,
                mes=mes,
                total_vendas=Decimal(total),
                numero_pedidos=pedidos,
            )

        # ── Categorias ───────────────────────────────────────────────────
        self.stdout.write("Criando categorias...")
        categorias_data = [
            ("Eletrônicos", "523450.80", 127, "#6366f1"),
            ("Roupas e Acessórios", "342180.50", 312, "#8b5cf6"),
            ("Casa e Jardim", "198750.20", 89, "#06b6d4"),
            ("Alimentos e Bebidas", "287640.00", 245, "#10b981"),
            ("Esportes e Fitness", "156320.40", 67, "#f59e0b"),
            ("Livros e Educação", "98430.60", 198, "#ef4444"),
        ]
        categorias = []
        for nome, total, num_produtos, cor in categorias_data:
            cat = Categoria.objects.create(
                nome=nome,
                total_vendas=Decimal(total),
                numero_produtos=num_produtos,
                cor=cor,
            )
            categorias.append(cat)

        # ── Top produtos ─────────────────────────────────────────────────
        self.stdout.write("Criando produtos top...")
        produtos_data = [
            # (nome, idx_categoria, qtd_vendida, receita_total)
            ("iPhone 15 Pro Max 256GB", 0, 234, "421200.00"),
            ('MacBook Air M3 15"', 0, 89, "534000.00"),
            ("Samsung Galaxy S24 Ultra", 0, 178, "338200.00"),
            ("Tênis Nike Air Max 2024", 1, 523, "156900.00"),
            ("Jaqueta North Face Puffer", 1, 234, "117000.00"),
            ("Mochila Adidas Originals 30L", 1, 712, "85440.00"),
            ("Kit Ferramentas Tramontina 127pc", 2, 345, "103500.00"),
            ("Liquidificador Oster Titan Pro", 2, 678, "88140.00"),
            ("Café Especial Colombia 1 kg", 3, 1234, "98720.00"),
            ("Whey Protein 2 kg Gold Standard", 4, 456, "91200.00"),
        ]
        for nome, cat_idx, qtd, receita in produtos_data:
            ProdutoTop.objects.create(
                nome=nome,
                categoria=categorias[cat_idx],
                quantidade_vendida=qtd,
                receita_total=Decimal(receita),
            )

        # ── KPIs ─────────────────────────────────────────────────────────
        self.stdout.write("Criando KPIs...")
        kpis_data = [
            ("Receita Total", "R$ 2.497.208", Decimal("18.5"), "currency", "indigo"),
            ("Total de Pedidos", "7.265", Decimal("12.3"), "shopping-bag", "violet"),
            ("Ticket Médio", "R$ 343,77", Decimal("5.2"), "trending-up", "cyan"),
            ("Clientes Ativos", "4.312", Decimal("24.7"), "users", "emerald"),
        ]
        for ordem, (nome, valor, variacao, icone, cor) in enumerate(kpis_data):
            KPI.objects.create(
                nome=nome,
                valor=valor,
                variacao=variacao,
                icone=icone,
                cor=cor,
                ordem=ordem,
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\n✔ Dados de demonstração criados com sucesso!\n"
                "  • 12 vendas mensais\n"
                "  • 6 categorias\n"
                "  • 10 produtos top\n"
                "  • 4 KPIs"
            )
        )
