from django.db import models
from django.contrib.auth.models import User


class Personne(models.Model):
	SHIRT_SIZES = (
		("F", "Féminin"),("M", "Masculin")
	)

	nom = models.CharField(max_length=50)
	prenom = models.CharField(max_length=50)
	sexe = models.CharField(max_length=1, choices=SHIRT_SIZES)
	date = models.DateField()
	user= models.OneToOneField(User, on_delete=models.CASCADE, null=True)
	class Meta:
		abstract = True # Permet de rendre une classe abstraite
