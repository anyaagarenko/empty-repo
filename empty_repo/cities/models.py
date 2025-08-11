from django.db import models


class City(models.Model):
    name = models.CharField()


class Person(models.Model):
    city = models.ForeignKey(on_delete=models.DO_NOTHING, to=City)
    name = models.CharField()
