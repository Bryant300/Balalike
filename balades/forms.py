from django import forms

from .models import Balade, Publication


class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = ('balade', 'texte', 'photo', 'description_photo')
        labels = {
            'balade': 'Balade associée',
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
        photo = self.cleaned_data['photo']
        if photo.image.format not in {'JPEG', 'PNG', 'WEBP'}:
            raise forms.ValidationError('Choisissez une image JPG, PNG ou WebP.')
        return photo
