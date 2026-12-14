from django import forms

from .models import Balade, ProfilUtilisateur, Publication


class AvatarProfilForm(forms.ModelForm):
    avatar = forms.ChoiceField(
        choices=(('', 'Icône officielle Balalike'), *ProfilUtilisateur._meta.get_field('avatar').choices),
        required=False,
        widget=forms.RadioSelect,
    )

    class Meta:
        model = ProfilUtilisateur
        fields = ('avatar',)
        labels = {'avatar': 'Choisir un avatar'}
        widgets = {'avatar': forms.RadioSelect}


class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = ('balade', 'texte', 'photo', 'description_photo')
        labels = {
            'balade': 'Balade associée (facultatif)',
            'texte': 'Votre texte',
            'photo': 'Photo',
            'description_photo': 'Description de la photo',
        }
        help_texts = {
            'photo': 'Image JPG, PNG ou WebP, 8 Mo maximum.',
            'description_photo': 'Décrivez brièvement l’image pour les personnes qui ne peuvent pas la voir.',
        }
        widgets = {
            'texte': forms.Textarea(attrs={'rows': 5, 'maxlength': 1200}),
            'photo': forms.ClearableFileInput(attrs={'accept': 'image/jpeg,image/png,image/webp'}),
            'description_photo': forms.TextInput(attrs={'maxlength': 180}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['balade'].queryset = Balade.objects.filter(statut=Balade.Statut.VALIDEE)

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo and photo.image.format not in {'JPEG', 'PNG', 'WEBP'}:
            raise forms.ValidationError('Choisissez une image JPG, PNG ou WebP.')
        return photo
