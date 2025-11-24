from django.db import models

class Matiere(models.Model):
	nom = models.CharField(max_length=50,unique=True)
	enseignant= models.ForeignKey('Enseignant', on_delete=models.CASCADE)
	
	def __str__(self):
			return f"{self.nom} "
			
	class Meta:
		verbose_name= "matière"
