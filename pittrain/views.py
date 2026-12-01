from django.db.models import Count
from django.shortcuts import render
from .models import PITAirportTrainFact


def fact_chart(request):
    rows = (
        PITAirportTrainFact.objects
        .values("dateAdded")
        .annotate(count=Count("id"))
        .order_by("dateAdded")
    )
    labels = [str(r["dateAdded"]) for r in rows]
    counts = [r["count"] for r in rows]
    return render(request, "pittrain/chart.html", {"labels": labels, "counts": counts})