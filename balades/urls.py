from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('balades/', views.catalogue, name='catalogue'),
    path('inscription/', views.inscription, name='inscription'),
    path('fil/', views.fil, name='fil'),
    path('profil/', views.profil, name='profil'),
    path('publications/nouvelle/', views.creer_publication, name='creer_publication'),
    path('publications/<int:pk>/photo/', views.publication_photo, name='publication_photo'),
]
