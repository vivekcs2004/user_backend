from rest_framework import serializers
from api.models import User
class UserSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)
    username= serializers.CharField()
    email = serializers.CharField()
    password = serializers.CharField()
    age = serializers.IntegerField()

    def validate(self, data):

        username = data.get("username")
        qs = User.objects.filter(username=username)

        if qs.exists():
            raise serializers.ValidationError("username already exists")
     
    
        email = data.get("email")
        qs = User.objects.filter(email=email)

        if qs.exists():
            raise serializers.ValidationError("email already exists")
        

        if data.get("age") <= 0:

            raise serializers.ValidationError("invalid age")
        

        return data