from django.shortcuts import render
from django.http import HttpResponse
from notes.models import Eleve,Matiere
from django.shortcuts import get_object_or_404

def matieres(request):
	matieres=Matiere.objects.all()
	listes_matiere={
		"matieres":matieres
	}
	return render(request, "notes/matieres.html",listes_matiere)



def matiere(request,id):
	matiere=get_object_or_404(Matiere,id=id)
	eleves=matiere.eleve_set.all()
	# print(eleves)
	listes_matiere={
		"matiere": matiere,
		"eleves": eleves
	}
	return render(request, "notes/detail_matiere.html",listes_matiere)
