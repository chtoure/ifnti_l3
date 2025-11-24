from rest_framework.routers import DefaultRouter
from django.urls import  path , include
# from .views import EnseignantViewSet
from . import views

# router=DefaultRouter()
# router.register('api_notes', EnseignantViewSet)
urlpatterns = [
    # path('',include(router.urls)),
    path('list_enseignants', views.listEnseignants,name='listes'),
]