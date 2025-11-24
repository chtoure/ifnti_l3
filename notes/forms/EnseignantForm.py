from django.forms import ModelForm
from notes.models import Enseignant
import re  # Ajoutez ceci pour utiliser les expressions régulières

class EnseignantForm(ModelForm):
    class Meta:
        model=Enseignant
        fields=["id","nom","prenom","sexe","date"]
        labels={
            "id":" Numero ",
            "nom": " Nom ",
            "prenom": " Prenom ",
            "sexe": " Sexe ",
            "date": " Date "
        }
    
    def clean(self):
        nom = self.cleaned_data.get("nom")
        prenom = self.cleaned_data.get("prenom")

        # Validation du nom pour s'assurer qu'il ne contient pas de chiffres
        if nom and not re.match(r'^[A-Za-z\s]+$', nom):
            self.add_error("nom", "Le nom ne doit contenir que des lettres et des espaces.")
        
        if prenom and not re.match(r'^[A-Za-z\s]+$', prenom):
            self.add_error("prenom", "Le prenom ne doit contenir que des lettres et des espaces.")