from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('signaler/', views.signaler_incident, name='signaler_incident'),
    path('education/<int:id>/', views.details_article, name='details_article'), # Nouvelle route !
]