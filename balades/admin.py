from django.contrib import admin
from django import forms

from .models import Balade, Publication


@admin.register(Balade)
class BaladeAdmin(admin.ModelAdmin):
    list_display = ('titre', 'commune', 'distance_km', 'auteur', 'statut', 'creee_le')
    list_filter = ('statut', 'commune')
    search_fields = ('titre', 'commune', 'auteur__username')


class PublicationAdminForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = '__all__'
        widgets = {'photo': forms.FileInput}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['balade'].queryset = Balade.objects.filter(statut=Balade.Statut.VALIDEE)


@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    form = PublicationAdminForm
    list_display = ('auteur', 'balade', 'creee_le')
    list_filter = ('creee_le',)
    search_fields = ('auteur__username', 'balade__titre', 'texte')
    readonly_fields = ('creee_le',)
