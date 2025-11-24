from django.urls import  path
from . import views
app_name= 'notes'  # Permet de definir l'espace de nom d'une application 
urlpatterns = [
    path("", views.index, name="index"),
    path("eleves/", views.eleves, name="eleves"),
    path("enseignants/", views.enseignants, name="enseignants"),
    path("eleve/<int:id>/", views.eleve, name="eleve"),
    path("matieres/", views.matieres, name="matieres"),
    path("matiere/<int:id>/", views.matiere, name="matiere"),
    path("niveau/<int:id>/", views.niveau, name="niveau"),
    path("add_notes/<int:matiere_id>/<int:eleve_id>/", views.add_notes, name="note_add"),
    path("add_note/<int:id_eleve>/<int:id_matiere>/", views.add_note, name="add_note"),
    path("add_eleve/", views.add_eleve, name="add_eleve"),
    path("add_enseignant/", views.add_enseignant, name="add_enseignant"),
    path("update_eleve/<int:id>/", views.update_eleve, name="update_eleve"),
    path("update_enseignant/<int:id>/", views.update_enseignant, name="update_enseignant"),
    path("readpdf/", views.listEleves, name="readPdf"),
    path("readpdf_elv_niv/<int:id>/", views.liste_niveauElv, name="readPdfElvNiv"),
    path("notesElv/<int:matiere_id>/", views.notesEleves, name="readPdf"),
]
