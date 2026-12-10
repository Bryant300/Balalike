from django.contrib import admin
from .models import Balade


@admin.register(Balade)
class BaladeAdmin(admin.ModelAdmin):
    list_display = ('titre', 'commune', 'distance_km', 'auteur', 'statut', 'creee_le')
    list_filter = ('statut', 'commune')
    search_fields = ('titre', 'commune', 'auteur__username')
