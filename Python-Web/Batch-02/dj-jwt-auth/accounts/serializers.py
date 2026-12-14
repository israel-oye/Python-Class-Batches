from rest_framework import serializers

from accounts.models import CustomUser


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'id', 
            'email', 
            'first_name', 
            'last_name',
            'password',
            'phone_number',
            'confirm_password'
        ]

    def validate_email(self, data):
        if CustomUser.objects.filter(email=data).first():
            raise serializers.ValidationError("Email is registered")
        return data

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError("Passwords do not match")
        return super().validate(attrs)

    def create(self, validated_data):
        print(validated_data)
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        new_user = CustomUser(**validated_data)
        print(new_user.__dict__)
        new_user.set_password(password)
        new_user.save()
        print(new_user.__dict__)

        return new_user


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        exclude = ['password',]