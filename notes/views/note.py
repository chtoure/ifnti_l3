from django.http import HttpResponse
from notes.models import Eleve,Matiere,Note
from django.shortcuts import get_object_or_404
from django.shortcuts import render
from notes.forms import NoteForm
from django.core.exceptions import ValidationError
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required("notes.add_note")
def add_notes(request,matiere_id,eleve_id):

    eleve_recup=get_object_or_404(Eleve,id=eleve_id)
    matiere_recup=get_object_or_404(Matiere,id=matiere_id)

    if request.method=="POST":
        
        form=NoteForm(request.POST)
        if form.is_valid():
            valeur_note=request.POST.get("valeur")
            note=Note(valeur=valeur_note,eleve=eleve_recup,matiere=matiere_recup)
            try:
                note.save()
            except ValidationError as e:
                return HttpResponse(f"Validation error: {e}")
            note.save()
            return HttpResponse(f"Note de l'élève {eleve_recup.nom} {eleve_recup.prenom} de la matiere {matiere_recup.nom} est {valeur_note}")
        else:
            return HttpResponse("Le formulaire n'est pas valide")
    
    else :
        
        note_form=NoteForm()
        matieres=eleve_recup.matiere.all()

        for matiere in matieres :
            if matiere.id==matiere_recup.id:
                return render(request,"notes/add_notes.html", {"matiere":matiere_recup, "eleve":eleve_recup,"note_form":note_form})
        
        return HttpResponse(f" Exception Levé: {eleve_recup.nom} {eleve_recup.prenom}  ne suis pas la matiere {matiere_recup.nom}")


@login_required
@permission_required("notes.add_note")
def add_note(request,id_eleve,id_matiere):
    eleve_recup=get_object_or_404(Eleve,id=id_eleve)
    matiere_recup=get_object_or_404(Matiere,id=id_matiere)

    if request.method=="POST":
        
        form=NoteForm(request.POST)
        if form.is_valid():
            valeur_note=request.POST.get("valeur")
            note=Note(valeur=valeur_note,eleve=eleve_recup,matiere=matiere_recup)
            try:
                note.save() # Valide tous les champs du modèle
            except ValidationError as e:
                return HttpResponse(f"Validation error: {e}")
            note.save()
            return HttpResponse(f"Note de l'élève {eleve_recup.nom} {eleve_recup.prenom} de la matiere {matiere_recup.nom} est {valeur_note}")
        else:
            return HttpResponse("Le formulaire n'est pas valide")
    
    else :
        
        note_form=NoteForm()
        matieres=eleve_recup.matiere.all()

        for matiere in matieres :
            if matiere.id==matiere_recup.id:
                return render(request,"notes/add_note.html", {"matiere":matiere_recup, "eleve":eleve_recup,"note_form":note_form})
        
        return HttpResponse(f" Exception Levé: {eleve_recup.nom} {eleve_recup.prenom}  ne suis pas la matiere {matiere_recup.nom}")