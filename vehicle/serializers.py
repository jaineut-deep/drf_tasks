from rest_framework import serializers
from vehicle.models import Car, Moto, Mileage
from vehicle.validators import TitleValidator


class MileageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Mileage
        fields = "__all__"


class CarSerializer(serializers.ModelSerializer):
    last_mileage = serializers.IntegerField(source="mileages.all.first.mileage", allow_null=True, read_only=True)
    mileages = MileageSerializer(many=True, read_only=True)

    class Meta:
        model = Car
        fields = "__all__"


class MotoSerializer(serializers.ModelSerializer):
    last_mileage = serializers.SerializerMethodField()

    class Meta:
        model = Moto
        fields = "__all__"

    def get_last_mileage(self, instance):
        if instance.mileages.all().first():
            return instance.mileages.all().first().mileage
        return 0


class MotoMileageSerializer(serializers.ModelSerializer):
    moto = MotoSerializer()

    class Meta:
        model = Mileage
        fields = ["mileage", "year", "moto"]


class MotoCreateSerializer(serializers.ModelSerializer):
    mileages = MileageSerializer(many=True)

    class Meta:
        model = Moto
        fields = "__all__"
        validators = [
            TitleValidator(field="title"),
            serializers.UniqueTogetherValidator(fields=["title", "description"], queryset=Moto.objects.all())
        ]

    def create(self, validated_data):
        mileages = validated_data.pop("mileages")

        moto_item = Moto.objects.create(**validated_data)

        for m in mileages:
            Mileage.objects.create(**m, moto=moto_item)
        return moto_item
