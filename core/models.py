from django.db import models
from django.contrib.auth.models import User

# 1. Modèle pour les Signalements d'incidents par les citoyens
class Signalement(models.Model):
    TYPES_INCIDENTS = [
        ('DEPOT_SAUVAGE', 'Dépôt sauvage d\'ordures'),
        ('INONDATION', 'Inondation'),
        ('EROSION', 'Érosion / Éboulement'),
        ('POLLUTION_EAU', 'Pollution de cours d\'eau'),
        ('AUTRE', 'Autre incident écologique'),
    ]

    STATUS_CHOICES = [
        ('SIGNALE', 'Signalé'),
        ('EN_COURS', 'En cours de traitement'),
        ('RESOLU', 'Résolu'),
    ]

    titre = models.CharField(max_length=150)
    description = models.TextField()
    type_incident = models.CharField(max_length=20, choices=TYPES_INCIDENTS)
    image = models.ImageField(upload_to='signalements/', blank=True, null=True)
    
    # Géolocalisation (coordonnées GPS simples pour Leaflet)
    latitude = models.FloatField()
    longitude = models.FloatField()
    
    statut = models.CharField(max_length=15, choices=STATUS_CHOICES, default='SIGNALE')
    cree_par = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_type_incident_display()} - {self.titre} ({self.date_creation.strftime('%d/%m/%Y')})"


# 2. Modèle pour les Points de Dépôt / Collecte des déchets
class PointDeDepot(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    actif = models.BooleanField(default=True)

    def __str__(self):
        return self.nom


# 3. Modèle pour l'Espace d'Éducation Écologique
class ArticleEducatif(models.Model):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    image = models.ImageField(upload_to='articles/', blank=True, null=True)
    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre
