from django.conf import settings
from django.db import models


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
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='balades_proposees')
    statut = models.CharField(max_length=12, choices=Statut.choices, default=Statut.EN_ATTENTE)
    creee_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creee_le']

    def __str__(self):
        return self.titre
