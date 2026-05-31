from config import settings
from django.db import models

# Create your models here.
class Car(models.Model):
    title = models.CharField(max_length=150, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    owner = models.ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Владелец")

    def __str__(self):
        return f"{self.title}"

    class Meta:
        verbose_name = "машина"
        verbose_name_plural = "машины"


class Moto(models.Model):
    title = models.CharField(max_length=150, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    owner = models.ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Владелец")

    def __str__(self):
        return f"{self.title}"

    class Meta:
        verbose_name = "мотоцикл"
        verbose_name_plural = "мотоциклы"


class Mileage(models.Model):
    car = models.ForeignKey(to=Car, on_delete=models.CASCADE, null=True, blank=True, related_name="mileages")
    moto = models.ForeignKey(to=Moto, on_delete=models.CASCADE, null=True, blank=True, related_name="mileages")

    mileage = models.PositiveIntegerField(verbose_name="Пробег")
    year = models.PositiveSmallIntegerField(verbose_name="Год_регистрации")

    def __str__(self):
        return f"{self.moto if self.moto else self.car} - {self.year}"

    class Meta:
        verbose_name = "пробег"
        verbose_name_plural = "пробег"
        ordering = ["-year"]
