from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def index(request):
    from graficos.models import KPI, VendaMensal

    kpis = KPI.objects.order_by("ordem")
    ultima_venda = VendaMensal.objects.order_by("-ano", "-mes").first()
    total_meses = VendaMensal.objects.count()

    context = {
        "titulo": "Dashboard",
        "kpis": kpis,
        "ultima_venda": ultima_venda,
        "total_meses": total_meses,
    }
    return render(request, "pagina_inicial/index.html", context)
