from django.shortcuts import render
from django.http import HttpResponse
from notes.models import Eleve,Matiere,Note,Niveau
from django.shortcuts import get_object_or_404
from notes.forms import EleveForm
def eleves(request):
	eleves=Eleve.objects.all()
	listes_eleves={
		"eleves": eleves
	}
	return render(request,"notes/eleves.html",listes_eleves)



def eleve(request,id):
	eleve_recup=get_object_or_404(Eleve,id=id)
	# print(eleve.matiere.all())  Recupere les matieres dont l'eleve suit
	Notes=Note.objects.filter(eleve=eleve_recup)
	details_eleve={
		"eleve":eleve_recup,
		"matieres":eleve_recup.matiere.all(),
		"notes":Notes
	}
	return render(request,"notes/detail_eleve.html",details_eleve)




def add_eleve(request):
	if request.method=="POST":
		form=EleveForm(request.POST)
		if form.is_valid():
			form.save()
			return HttpResponse(f"Eleve Creer")
		else :
			return HttpResponse("Le formulaire n'est pas valide")
	else:
		form_eleve=EleveForm()
		return render(request,"notes/add_eleve.html",{"form_eleve":form_eleve})


def update_eleve(request, id):
	eleve=get_object_or_404(Eleve,id=id)
	if request.method=="POST":
		form=EleveForm(request.POST,instance=eleve)
		if form.is_valid():
			form.save()
			return HttpResponse(f"Eleve Modifier")
		else :
			return HttpResponse("Le formulaire n'est pas valide")
	else:
		
		# Prend les données d'un eleve pour le mettre dans le formulaire 
		form_eleve=EleveForm(instance=eleve)   
		return render(request,"notes/update_eleve.html",{"form_eleve":form_eleve,"eleve":eleve})