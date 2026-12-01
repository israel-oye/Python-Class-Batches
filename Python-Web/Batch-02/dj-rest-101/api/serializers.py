from rest_framework import serializers

from api.models import GradeChoices, Student


class StudentCreateSerializer(serializers.Serializer):
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    age = serializers.IntegerField()
    grade = serializers.ChoiceField(choices=GradeChoices.choices)

    def validate_age(self, value: int):
        if value < 16:
            raise serializers.ValidationError(detail='Age must be above 16')
        return value

    def create(self, validated_data):
        return Student.objects.create(**validated_data)


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
