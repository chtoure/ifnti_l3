from django.shortcuts import render
# from rest_framework import viewsets
from notes.models import Enseignant
from .serializers import EnseignantSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404


# Create your views here.

# class EnseignantViewSet(viewsets.ModelViewSet):
#     queryset=Enseignant.objects.all()
#     serializer_class=EnseignantSerializer


@api_view(['GET','POST'])
def listEnseignants(request):
    if request.method == 'GET':
        enseignants=Enseignant.objects.all()
        serializer=EnseignantSerializer(enseignants,many=True)
        return Response(serializer.data)
    elif request.method == 'POST' :
        serializer=EnseignantSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors)




# api_view(['GET','PUT','DELETE'])
# def listEnseignant(request,id):
#     if request.method == 'GET':
#         enseignants=et_object_or_404(Enseignant,id=id)
#         serializer=EnseignantSerializer(enseignants)
#         return Response(serializer.data)
#     elif request.method=='PUT':
#         serializer=EnseignantSerializer(instance=)