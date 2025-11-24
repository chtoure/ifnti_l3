from django.db import models
from .Personne import Personne

class Enseignant(Personne): 
	matricule = models.CharField(max_length=15, unique=True, null=True) 

	def __str__(self):
			return self.nom+" "+self.prenom
	
	def save(self, *args, **kwargs):
        # Génération du matricule
		if not self.matricule:  # Ne générez le matricule que si ce n'est pas déjà fait
			self.matricule = self.generer_matricule()
		super().save(*args, **kwargs)  # Appel à la méthode save de la classe parent

	def generer_matricule(self):
        # Récupération des deux premiers caractères du nom et du prénom
		nom_part = self.nom[:2].upper()  # Convertir en majuscules
		prenom_part = self.prenom[:2].upper()
		sexe_part = self.sexe.upper()  # Assurez-vous que le sexe est en majuscule
		annee_naissance_part = str(self.date.year)[2:]  # Récupérer les deux derniers chiffres de l'année

		# Concaténation des parties pour former le matricule
		matricule = f"{nom_part}{prenom_part}{sexe_part}{annee_naissance_part}"
		return matricule