from django.contrib import admin
from django.contrib import messages
from django import forms
from django.http import HttpResponseRedirect

from .models import Balade, Publication


@admin.register(Balade)
class BaladeAdmin(admin.ModelAdmin):
    change_form_template = 'admin/balades/balade/change_form.html'
    list_display = ('titre', 'commune', 'distance_km', 'auteur', 'statut', 'creee_le')
    list_filter = ('statut', 'commune')
    search_fields = ('titre', 'commune', 'auteur__username')

    def response_change(self, request, obj):
        if '_valider' in request.POST:
            obj.statut = Balade.Statut.VALIDEE
            obj.save(update_fields=('statut',))
            self.message_user(request, 'La balade a été validée.', messages.SUCCESS)
            return HttpResponseRedirect(request.path)
        if '_refuser' in request.POST:
            obj.statut = Balade.Statut.REFUSEE
            obj.save(update_fields=('statut',))
            self.message_user(request, 'La balade a été refusée.', messages.SUCCESS)
            return HttpResponseRedirect(request.path)
        return super().response_change(request, obj)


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
