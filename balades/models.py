import uuid
from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from .validators import validate_photo_size


AVATAR_CHOICES = (
    ('avatar_1', 'Avatar 1'),
    ('avatar_2', 'Avatar 2'),
    ('avatar_3', 'Avatar 3'),
)


class ProfilUtilisateur(models.Model):
    utilisateur = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profil_balalike',
    )
    avatar = models.CharField(max_length=16, choices=AVATAR_CHOICES, blank=True, default='')

    def __str__(self):
        return f'Profil de {self.utilisateur}'


def publication_photo_path(instance, filename):
    extension = Path(filename).suffix.lower()
    if extension not in {'.jpg', '.jpeg', '.png', '.webp'}:
        extension = ''
    return f'publications/{uuid.uuid4().hex}{extension}'


def balade_photo_path(instance, filename):
    extension = Path(filename).suffix.lower()
    if extension not in {'.jpg', '.jpeg', '.png', '.webp'}:
        extension = ''
    return f'balades/{uuid.uuid4().hex}{extension}'


class Balade(models.Model):
    class Statut(models.TextChoices):
        EN_ATTENTE = 'en_attente', 'En attente'
        VALIDEE = 'validee', 'Validée'
        REFUSEE = 'refusee', 'Refusée'

    titre = models.CharField(max_length=150)
    description = models.TextField()
    commune = models.CharField(max_length=100)
    distance_km = models.DecimalField(max_digits=6, decimal_places=2)
    lien_trace = models.URLField()
    photo = models.ImageField(
        upload_to=balade_photo_path,
        max_length=500,
        validators=[validate_photo_size],
        blank=True,
    )
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='balades_proposees')
    statut = models.CharField(max_length=12, choices=Statut.choices, default=Statut.EN_ATTENTE)
    creee_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creee_le']

    def __str__(self):
        return self.titre


class Publication(models.Model):
    balade = models.ForeignKey(
        Balade,
        on_delete=models.SET_NULL,
        related_name='publications',
        null=True,
        blank=True,
    )
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='publications')
    texte = models.TextField(max_length=1200)
    # Vercel Blob URLs are longer than Django's ImageField default (100 chars).
    photo = models.ImageField(
        upload_to=publication_photo_path,
        max_length=500,
        validators=[validate_photo_size],
        blank=True,
    )
    description_photo = models.CharField(max_length=180, blank=True, default='')
    creee_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creee_le']

    def clean(self):
        super().clean()
        if self.balade is not None and self.balade.statut != Balade.Statut.VALIDEE:
            raise ValidationError({'balade': 'Une publication doit être liée à une balade validée.'})

    def __str__(self):
        return f'{self.auteur} · {self.balade or "Balade personnelle"}'
