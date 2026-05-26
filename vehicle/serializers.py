from rest_framework import serializers
from vehicle.models import Car, Moto, Mileage


class MileageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Mileage
        fields = "__all__"


class CarSerializer(serializers.ModelSerializer):
    last_mileage = serializers.IntegerField(source="mileage_set.all.first.mileage", allow_null=True)
    mileage = MileageSerializer(source="mileage_set", many=True)

    class Meta:
        model = Car
        fields = "__all__"


class MotoSerializer(serializers.ModelSerializer):
    last_mileage = serializers.SerializerMethodField()

    class Meta:
        model = Moto
        fields = "__all__"

    def get_last_mileage(self, instance):
        if instance.mileage_set.all().first():
            return instance.mileage_set.all().first().mileage
        return 0


class MotoMileageSerializer(serializers.ModelSerializer):
    moto = MotoSerializer()

    class Meta:
        model = Mileage
        fields = ["mileage", "year", "moto"]
