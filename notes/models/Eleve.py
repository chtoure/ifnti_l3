from django.db import models
#from .Niveau import Niveau
#from .Matiere import Matiere
from .Personne import Personne

class Eleve(Personne):
	id = models.BigAutoField(primary_key=True)
	niveau = models.ForeignKey('Niveau', on_delete=models.CASCADE)
	matiere = models.ManyToManyField('Matiere',blank=True,verbose_name="Matières suivies par l'étudiant") # blank=True permet que le champ peut etre vide
	matricule = models.CharField(max_length=15, unique=True, null=True) 
	
	def __str__(self):
			return f" {self.nom} {self.prenom} "	
	class Meta:
		verbose_name= "élève"


	def save(self, *args, **kwargs):
        # Génération du matricule
		if not self.matricule:  # Ne générez le matricule que si ce n'est pas déjà fait
			self.matricule = self.generer_matricule()
		super().save(*args, **kwargs)  # Appel à la méthode save de la classe parent
		
		# Vérifiez si le champ matieres est vide
		if not self.matiere.exists():
            # Ajoutez des matières par défaut ici
			matieres=self.ajouter_matieres()
			for mat in matieres:
				self.matiere.add(mat)  # Associez les matières a l'eleve
				print(mat)

	def generer_matricule(self):
        # Récupération des deux premiers caractères du nom et du prénom
		nom_part = self.nom[:2].upper()  # Convertir en majuscules
		prenom_part = self.prenom[:2].upper()
		sexe_part = self.sexe.upper()  # Assurez-vous que le sexe est en majuscule
		annee_naissance_part = str(self.date.year)[2:]  # Récupérer les deux derniers chiffres de l'année

		# Concaténation des parties pour former le matricule
		matricule = f"{nom_part}{prenom_part}{sexe_part}{annee_naissance_part}"
		return matricule
	
	def ajouter_matieres(self):
		# Recuperation du niveau et des matieres de cet niveau:
		niv_recup=self.niveau
		matieres=niv_recup.matiere.all()
		return matieres