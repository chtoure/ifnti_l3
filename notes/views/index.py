from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from notes.models import Eleve, Matiere, Niveau


# @login_required
def index(request):
	eleves=Eleve.objects.all()
	matieres=Matiere.objects.all()
	niveaux=Niveau.objects.all()
	listes={
		"eleves": eleves,
		"matieres":matieres,
		"niveaux":niveaux
	}
	return render(request,"notes/index.html",listes)
