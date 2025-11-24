from django.http import FileResponse,HttpResponseNotFound, HttpResponse
import os
from notes.models import Eleve, Niveau, Matiere, Note
from Templating_ifnti.controlleur import generate_pdf
from Templating_ifnti.Controlleur_note import generate_pdf_notes
from django.shortcuts import get_object_or_404

def listEleves(request):
    # Chemin vers le dossier contenant vos fichiers PDF
    # file_path = os.path.join('Templating_ifnti/out/images', 'DocResumeLaraTex.pdf')

    eleves=Eleve.objects.all()
    liste_eleves={
        "eleves": eleves
    }
    generate_pdf(liste_eleves)
    
    file_path='Templating_ifnti/out/liste_eleves.pdf'
    
    # Vérifiez si le fichier existe
    if os.path.exists(file_path):
        # Lit le pdf (ouvre le pdf)
        return FileResponse(open(file_path, 'rb'), content_type='application/pdf')
    else:
        return HttpResponseNotFound("Le fichier PDF n'a pas été trouvé.")



def liste_niveauElv(request,id):
    niveau_recup=get_object_or_404(Niveau,id=id)
    eleves=Eleve.objects.filter(niveau=niveau_recup)
    liste_eleves={
        "eleves": eleves
    }
    generate_pdf(liste_eleves)
    
    file_path='Templating_ifnti/out/liste_eleves.pdf'
    
    # Vérifiez si le fichier existe
    if os.path.exists(file_path):
        
        # Lit le pdf (ouvre le pdf)
        return FileResponse(open(file_path, 'rb'), content_type='application/pdf')
    else:
        return HttpResponseNotFound("Le fichier PDF n'a pas été trouvé.")


def notesEleves(request, matiere_id):
    notes=Note.objects.filter(matiere=matiere_id)
    matiere=get_object_or_404(Matiere,id=matiere_id)
    listes={
        "notes":notes,
        "matiere":matiere
    }
    generate_pdf_notes(listes)

    file_path='Templating_ifnti/out/liste_eleves_notes.pdf'
    
    # Vérifiez si le fichier existe
    if os.path.exists(file_path):
        
        # Lit le pdf (ouvre le pdf)
        return FileResponse(open(file_path, 'rb'), content_type='application/pdf')
    else:
        return HttpResponseNotFound("Le fichier PDF n'a pas été trouvé.")



# def notesSynthese(request):
#     eleves=Eleve.objects.all()
#     notes=Note.objects.all()

