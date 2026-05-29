from .models import User
from rest_framework import serializers

class RegistrationSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)

    class Meta:
        model=User
        fields=['username','email','password','first_name','last_name','phone','bio','profile_photo']

    def create(self,validated_data):
        password=validated_data.pop('password')
        user=User(**validated_data)
        user.set_password(password)
        user.save()

        return user
    
class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model=User
        fields=['id','username','first_name','last_name','email','phone','bio','profile_photo']

class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['first_name','last_name','email','password','bio','phone','profile_photo']

        extra_kwargs={
            'password':{'write_only':True}
        }

    def update(self,instance,validated_data):
        password=validated_data.pop('password',None)

        for attr,value in validated_data.items():
            setattr(instance,attr,value)
        
        if password is not None:
            instance.set_password(password)

        instance.save()

        return instance



