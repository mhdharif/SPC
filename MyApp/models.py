from django.db import models

# Create your models here.

class Login(models.Model):
    username=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    type = models.CharField(max_length=50)

class Parent(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    gender=models.CharField(max_length=50)
    dob = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    phoneno = models.BigIntegerField()
    place = models.CharField(max_length=50)
    post = models.CharField(max_length=50)
    pin = models.CharField(max_length=50)
    district = models.CharField(max_length=50)
    status=models.CharField(max_length=50,default='')



class Review(models.Model):
    USERID = models.ForeignKey(Parent,on_delete=models.CASCADE)
    date=models.CharField(max_length=50)
    review=models.CharField(max_length=50)
    rating=models.CharField(max_length=50)


class Childphoneregistration(models.Model):
    PARENT=models.ForeignKey(Parent,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    phoneno=models.BigIntegerField()
    imeino=models.CharField(max_length=50)
    dob=models.DateField(default="2000-10-10")

class Calllogs(models.Model):
    CHILDID=models.ForeignKey(Childphoneregistration,on_delete=models.CASCADE)
    fromto= models.CharField(max_length=50)
    date=models.DateField()
    time=models.CharField(max_length=50)
    type=models.CharField(max_length=50)


class Contactbook(models.Model):
    CHILDID = models.ForeignKey(Childphoneregistration, on_delete=models.CASCADE)
    phoneno=models.CharField(max_length=200)
    name=models.CharField(max_length=50)
    time=models.CharField(max_length=50)
    date=models.DateField()

class Sms(models.Model):
    CHILDID = models.ForeignKey(Childphoneregistration, on_delete=models.CASCADE)
    sms=models.CharField(max_length=50)
    date=models.DateField()
    from_to=models.CharField(max_length=100)
    time=models.CharField(max_length=50)
    type=models.CharField(max_length=50)

class Event(models.Model):
    CHILDID = models.ForeignKey(Childphoneregistration, on_delete=models.CASCADE)
    date = models.DateField()
    event=models.CharField(max_length=50)

class Control(models.Model):
    CHILDID = models.ForeignKey(Childphoneregistration, on_delete=models.CASCADE)
    brightness=models.CharField(max_length=50)
    ringmode=models.CharField(max_length=50)
    touch=models.CharField(max_length=50)

class Zoneclient(models.Model):
    CHILDID = models.ForeignKey(Childphoneregistration, on_delete=models.CASCADE)
    place=models.CharField(max_length=50)
    date = models.DateField()
    time=models.CharField(max_length=50)

class Zone(models.Model):
    CHILDID = models.ForeignKey(Childphoneregistration, on_delete=models.CASCADE)
    day=models.CharField(max_length=50)
    fromtime=models.CharField(max_length=50)
    totime=models.CharField(max_length=50)
    place=models.CharField(max_length=50)



class Location(models.Model):
    CHILD=models.ForeignKey(Childphoneregistration,on_delete=models.CASCADE)
    logtitude=models.CharField(max_length=100)
    latitude=models.CharField(max_length=100)
    date = models.DateField()
    place=models.CharField(max_length=100)


