from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

from administracion.serializer import RolSerializer, UserSerializer
from administracion.models import Rol, User


# Create your views here.
@api_view(['GET'])
def prueba(request):
    respuesta = "Hola Mundo"
    return Response(respuesta)

@api_view(['GET', 'POST'])
def crudRol(request): 
    if request.method == 'GET':
        rols = Rol.objects.all()
        serializer = RolSerializer(rols, many=True)   
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = RolSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
@api_view(['GET', 'PUT', 'DELETE'])
def crudRol_detail(request, id):
    rol = Rol.objects.get(pk=id)
    if request.method == 'GET':
        serializer = RolSerializer(rol)
        return Response(serializer.data)
    if request.method == 'PUT':
        serializer = RolSerializer(rol, data=request.data,partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    if request.method == 'DELETE':
        rol.delete()
        return Response("eliminado")
    


@api_view(['GET', 'POST'])
def crudUser(request): 
    if request.method == 'GET':
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)   
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
@api_view(['GET', 'PUT', 'DELETE'])
def crudUser_detail(request, id):
    users = User.objects.get(pk=id)
    if request.method == 'GET':
        serializer = UserSerializer(users)
        return Response(serializer.data)
    if request.method == 'PUT':
        serializer = UserSerializer(users, data=request.data,partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    if request.method == 'DELETE':
        users.delete()
        return Response("eliminado")
    