from django.shortcuts import render
from .models import Signalement, PointDeDepot, ArticleEducatif

def accueil(request):

    from django.contrib.auth.models import User
    if not User.objects.filter(username="admin_ek").exists():
        User.objects.create_superuser("admin_ek", "admin@example.com", "MonMotDePasseSecurise123!")
        

    # Récupérer toutes les données de la base de données
    signalements = Signalement.objects.all()
    points_depot = PointDeDepot.objects.filter(actif=True)
    articles = ArticleEducatif.objects.all().order_by('-date_publication')[:3] # Les 3 derniers articles
    
    # Compteurs pour notre tableau de bord dynamique
    total_signalements = signalements.count()
    signalements_resolus = signalements.filter(statut='RESOLU').count()
    signalements_en_cours = signalements.filter(statut='EN_COURS').count()
    
    context = {
        'signalements': signalements,
        'points_depot': points_depot,
        'articles': articles,
        'total_signalements': total_signalements,
        'signalements_resolus': signalements_resolus,
        'signalements_en_cours': signalements_en_cours,
    }
    return render(request, 'core/accueil.html', context)

from django.shortcuts import render, redirect # Assure-toi d'importer redirect
from .forms import SignalementForm

def signaler_incident(request):
    if request.method == 'POST':
        form = SignalementForm(request.POST, request.FILES)
        if form.is_valid():
            form.save() # Enregistre directement l'incident dans la base de données !
            return redirect('accueil') # Redirige vers la carte
    else:
        form = SignalementForm()
    
    return render(request, 'core/signaler.html', {'form': form})

from django.shortcuts import get_object_or_404 # Assure-toi d'importer get_object_or_404

def details_article(request, id):
    article = get_object_or_404(ArticleEducatif, pk=id)
    return render(request, 'core/article.html', {'article': article})