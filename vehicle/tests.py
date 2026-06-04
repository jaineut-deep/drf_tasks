from unittest import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from users.models import User
from vehicle.models import Car, Mileage
from vehicle.serializers import CarSerializer


class VehicleTestCase(TestCase):

    def setUp(self):
        self.user_one = User.objects.create_user(username="exampleuser", email="example@example.com", password="123qwe")
        self.client_one = APIClient()


    def test_create_car(self):
        """
        Тестирование создания машины.
        """

        self.client_one.force_authenticate(user=self.user_one)

        obj = Car.objects.create(title="LADA Priora 2020", description="National used car with small mileage")
        mileage_obj = Mileage.objects.create(mileage=20000, year=2020)
        obj.mileages.add(mileage_obj)

        serializer = CarSerializer(obj)
        response = self.client_one.post(path="/cars/", data=serializer.data, format="json")
        response_data = response.json()

        print(response_data)
        print(serializer.data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response_data["title"], "LADA Priora 2020")
        self.assertEqual(response_data["description"], "National used car with small mileage")

    def test_get_list(self):
        """
        Тестирование отображения списка сущностей.
        """

        self.client_one.force_authenticate(user=self.user_one)
        my_objs = Car.objects.all()
        serializer = CarSerializer(my_objs, many=True)

        response = self.client_one.get(
            "/cars/",
        )
        response_data = response.json()
        print(response_data)
        print(serializer.data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response_data, serializer.data)

    def tearDown(self):
        User.objects.filter(username="exampleuser", email="example@example.com").delete()
        Car.objects.filter(title="LADA Priora 2020",
            description="National used car with small mileage",
            ).delete()
