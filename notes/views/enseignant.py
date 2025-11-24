from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from notes.models import Enseignant
from notes.forms import EnseignantForm

def enseignants(request):
	enseignants=Enseignant.objects.all()
	listes_Enseignantves={
		"enseignants": enseignants
	}
	return render(request,"notes/enseignants.html",listes_Enseignantves)


def add_enseignant(request):

	if request.method=="POST":
		form=EnseignantForm(request.POST)
		if form.is_valid():
			form.save()
			return HttpResponse(f"Enseignant Creer")
		else :
			return HttpResponse("Le formulaire n'est pas valide")
	else:
		FormEnseignant=EnseignantForm()
		return render(request,"notes/add_enseignant.html",{"FormEnseignant":FormEnseignant})


def update_enseignant(request, id):
	enseignant=get_object_or_404(Enseignant,id=id)
	if request.method=="POST":
		form=EnseignantForm(request.POST,instance=enseignant)
		if form.is_valid():
			form.save()
			return HttpResponse(f"Enseignant Modifier")
		else :
			return HttpResponse("Le formulaire n'est pas valide")
	else:
		
		# Prend les données d'un eleve pour le mettre dans le formulaire 
		FormEnseignant=EnseignantForm(instance=enseignant)   
		return render(request,"notes/update_enseignant.html",{"FormEnseignant":FormEnseignant,"enseignant":enseignant})