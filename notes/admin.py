from django.contrib import admin

from notes.models import Niveau
from notes.models import Eleve , Note
from notes.models import Enseignant
from notes.models import Matiere
from notes.forms import EleveForm


class EleveAdmin(admin.ModelAdmin):
     list_filter=('nom', 'prenom')
     form=EleveForm


admin.site.register(Niveau)
admin.site.register(Eleve, EleveAdmin)
admin.site.register(Enseignant)
admin.site.register(Matiere)
admin.site.register(Note)
