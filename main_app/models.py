from django.db import models

class Brand(models.Model):
    name=models.CharField(max_length=150)
    country=models.CharField(max_length=200)


    def __str__(self):
        return self.name


class Car(models.Model):
    name=models.CharField(max_length=200)
    price=models.IntegerField()
    year=models.IntegerField()
    description=models.TextField()
    image=models.ImageField(upload_to='cars/')
    brand=models.ForeignKey(Brand,on_delete=models.CASCADE)

    def __str__(self):
        return self.name

