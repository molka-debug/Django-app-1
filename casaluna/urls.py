from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),

    # Maisons
    path('maisons/', views.liste_maisons,
         name='liste_maisons'),
    path('maisons/ajouter/', views.ajouter_maison,
         name='ajouter_maison'),
    path('maisons/<int:pk>/', views.detail_maison,
         name='detail_maison'),
    path('maisons/<int:pk>/modifier/',
         views.modifier_maison, name='modifier_maison'),
    path('maisons/<int:pk>/supprimer/',
         views.supprimer_maison,
         name='supprimer_maison'),

    # Propriétaires
    path('proprietaires/<int:pk>/', views.detail_proprietaire, name='detail_proprietaire'),
    path('proprietaires/', views.liste_proprietaires,
         name='liste_proprietaires'),
    path('proprietaires/ajouter/',
         views.ajouter_proprietaire,
         name='ajouter_proprietaire'),
    path('proprietaires/<int:pk>/modifier/',
         views.modifier_proprietaire,
         name='modifier_proprietaire'),
    path('proprietaires/<int:pk>/supprimer/',
         views.supprimer_proprietaire,
         name='supprimer_proprietaire'),
]