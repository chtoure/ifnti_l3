from django.shortcuts import render
from django.http import HttpResponse
from notes.models import Eleve,Matiere,Niveau
from django.shortcuts import get_object_or_404

def niveau(request,id):
	niveau=get_object_or_404(Niveau,id=id)
	lists_niveau={
		"niveau":niveau,
		"matieres":niveau.matiere.all()
	}
	return render(request, "notes/detail_niveau.html",lists_niveau)