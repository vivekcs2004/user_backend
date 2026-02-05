from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from api.models import User
from api.serializers import UserSerializer

class UserCreateListView(APIView):

    def post(self,request,*args,**kwargs):

        

        data =request.data

       

        serializer_instance = UserSerializer(data=data)

    

        if serializer_instance.is_valid():

            # create User object

            User.objects.create(**data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
    

    def get(self,request,*args,**kwargs):

        qs = User.objects.all()

        serializer_instance = UserSerializer(qs,many=True)

        return Response(data=serializer_instance.data) 


class UserRetrieveUpdateDeleteView(APIView):

    def get(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        qs = User.objects.get(id=id)

        serializer_instance = UserSerializer(qs) 

        return Response(data=serializer_instance.data)    
    

    def put(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        serializer_instance = UserSerializer(data=request.data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            User.objects.filter(id=id).update(**cleaned_data)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)
        
    def delete(self,request,*args,**kwargs):

        id = kwargs.get("pk")

        User.objects.filter(id=id).delete()

        return Response({"message":"deleted"})
