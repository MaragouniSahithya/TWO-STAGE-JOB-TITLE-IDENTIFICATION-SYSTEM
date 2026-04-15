from django.db import models

# Create your models here.
from django.db.models import CASCADE


class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=10)
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    gender= models.CharField(max_length=30)
    address= models.CharField(max_length=30)


class job_title_identification(models.Model):

    company= models.CharField(max_length=300)
    education= models.CharField(max_length=300)
    experience= models.CharField(max_length=300)
    industry= models.CharField(max_length=300)
    jobdescription= models.CharField(max_length=3000)
    jobid= models.CharField(max_length=300)
    joblocation_address= models.CharField(max_length=300)
    numberofpositions= models.CharField(max_length=300)
    payrate= models.CharField(max_length=300)
    postdate= models.CharField(max_length=300)
    skills= models.CharField(max_length=300)
    Prediction= models.CharField(max_length=300)

class detection_accuracy(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

class detection_ratio(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)



