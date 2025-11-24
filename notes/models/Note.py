from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator



class Note(models.Model):
	valeur = models.FloatField(
		null=True,
		validators=[
            MinValueValidator(0.0),  # Valeur minimale
            MaxValueValidator(20.0)  # Valeur maximale
        ] 
	)
	eleve = models.ForeignKey('Eleve', on_delete=models.CASCADE)
	matiere = models.ForeignKey('Matiere', on_delete=models.CASCADE)
	
	def __str__(self):
			return f"Note: {self.valeur}  Matiere:{self.matiere.nom}   Eleve:{self.eleve.nom}"
