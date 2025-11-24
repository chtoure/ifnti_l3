from django.forms import ModelForm
from django.db.models import QuerySet
from django import forms
from notes.models import Eleve
import re  # Ajoutez ceci pour utiliser les expressions régulières

class EleveForm(ModelForm):
    class Meta:
        model=Eleve
        fields=["nom","prenom","sexe","date","niveau","matiere","user"]
        labels={
            "nom": " Nom ",
            "prenom": " Prenom ",
            "sexe": " Sexe ",
            "date": " Date ",
            "niveau": " Niveau ",
            "matiere": " Matiere "
        }
    
    def clean(self):
        # Récupération des champs
        niveau_recup = self.cleaned_data.get("niveau")  # Devrait être un seul objet
        matiere_recup = self.cleaned_data.get("matiere")  # Peut être un seul objet ou une liste
        nom = self.cleaned_data.get("nom")
        prenom = self.cleaned_data.get("prenom")

        # Validation du nom pour s'assurer qu'il ne contient pas de chiffres
        if nom and not re.match(r'^[A-Za-z\s]+$', nom):
            self.add_error("nom", "Le nom ne doit contenir que des lettres et des espaces.")
        
        if prenom and not re.match(r'^[A-Za-z\s]+$', prenom):
            self.add_error("prenom", "Le prenom ne doit contenir que des lettres et des espaces.")
        
        # Assurez-vous que matieres est une liste d'objets
        matieres = list(niveau_recup.matiere.all())

        # Traitez matiere_recup selon qu'il est unique ou multiple
        if isinstance(matiere_recup, QuerySet) or isinstance(matiere_recup, list):
            # Cas où plusieurs matières sont sélectionnées
            for mat in matiere_recup:
                if mat not in matieres:
                    raise forms.ValidationError("Vous devez choisir les matières qui correspondent au niveau.")
        else:
            # Cas où une seule matière est sélectionnée
            if matiere_recup not in matieres:
                raise forms.ValidationError("Vous devez choisir les matières qui correspondent au niveau.")

        return self.cleaned_data
