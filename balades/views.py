from django.shortcuts import render
from .models import Balade


def accueil(request):
    balades = Balade.objects.filter(statut=Balade.Statut.VALIDEE)
    commune = request.GET.get('commune', '').strip()
    distance = request.GET.get('distance', '').strip()
    if commune:
        balades = balades.filter(commune__icontains=commune)
    if distance:
        tranches = {
            'lt5': {'distance_km__lt': 5},
            '5-10': {'distance_km__gte': 5, 'distance_km__lt': 10},
            '10-15': {'distance_km__gte': 10, 'distance_km__lt': 15},
            'gte15': {'distance_km__gte': 15},
        }
        if distance in tranches:
            balades = balades.filter(**tranches[distance])
        else:
            # Keep supporting bookmarked URLs that used the former max-distance field.
            try:
                balades = balades.filter(distance_km__lte=float(distance))
            except ValueError:
                distance = ''
    return render(request, 'balades/accueil.html', {
        'balades': balades,
        'commune': commune,
        'distance': distance,
    })
