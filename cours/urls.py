from django.urls import path 
from .views import liste_cours, acceuil, ajouter_cours,modifier_cours, supprimer_cours, liste_enseignants, ajouter_enseignant, modifier_enseignant, supprimer_enseignant, connexion_utilisateur, deconnexion_utilisateur


urlpatterns = [ 
    path('', acceuil, name='acceuil'), 
    path('connexion/', connexion_utilisateur, name='connexion'),
    path('deconnexion/', deconnexion_utilisateur, name='deconnexion'),

    path('enseignant/', liste_enseignants, name='liste_enseignants'),
    path('ajouter_enseignant/', ajouter_enseignant, name='ajouter_enseignant'),
    path('modifier_enseignant/<int:id>/', modifier_enseignant, name='modifier_enseignant'),
    path('supprimer_enseignant/<int:id>/', supprimer_enseignant, name='supprimer_enseignant'),

    path('cours/', liste_cours, name='liste_cours'), 
    path('ajouter/', ajouter_cours, name='ajouter_cours'),
    path('modifier/<int:id>/', modifier_cours, name='modifier_cours'),
    path('supprimer/<int:id>/', supprimer_cours, name='supprimer_cours'),

    path('connexion/', connexion_utilisateur, name='connexion'),
]