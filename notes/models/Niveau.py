from django.db import models
#from .Matiere import Matiere

class Niveau(models.Model):
	nom = models.CharField(max_length=2,unique=True)
	matiere = models.ManyToManyField('Matiere')
	
	def __str__(self):
			return "Nom Niveau: " + self.nom
			
	class Meta:
		verbose_name_plural = "Niveaux"
