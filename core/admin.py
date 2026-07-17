from django.contrib import admin
from .models import Signalement, PointDeDepot, ArticleEducatif

# Enregistrement des modèles pour qu'ils soient visibles dans le panneau admin
admin.site.register(Signalement)
admin.site.register(PointDeDepot)
admin.site.register(ArticleEducatif)
