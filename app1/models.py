from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    rollno = models.IntegerField()
    branch = models.CharField(max_length=200)
    gender = models.CharField(max_length=10)
    adress = models.TextField()

    def __str__(self):
        return self.name


class StudentHistory(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    rollno = models.IntegerField()
    branch = models.CharField(max_length=200)
    gender = models.CharField(max_length=10)
    adress = models.TextField()

    def __str__(self):
        return self.name