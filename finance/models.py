from django.db import models
from django.contrib.auth.models import User, auth
from django_resized import ResizedImageField

# Create your models here.

#Lets create the signup table here
class Signup(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    passport = ResizedImageField(size=[320,300], upload_to="passport/", null=True, blank=True)
    name = models.CharField(max_length=500, null=True, blank=True)
    email = models.CharField(max_length=500, null=True, blank=True)
    phone = models.CharField(max_length=500, null=True, blank=True)
    dob = models.DateField(null=True, blank=True)
    ph = models.CharField(max_length=500, null=True, blank=True)
    gender = models.CharField(max_length=500, null=True, blank=True)
    location = models.CharField(max_length=500, null=True, blank=True)
    username = models.CharField(max_length=500, null=True, blank=True)
    password = models.CharField(max_length=500, null=True, blank=True)
    is_superuser = models.CharField(max_length=500, null=True, blank=True)
    reset = models.CharField(max_length=500, null=True, blank=True)
    payment = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=500, null=True, blank=True)
    class Meta:
        managed = True
        db_table = 'signup'

class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=355)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=500)
    date = models.DateField()
    description = models.TextField(blank=True, null=True)

    

    class Meta:         
        managed = True
        db_table = 'expenses'
    

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        managed = True
        db_table = 'category'

class Budget(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    title = models.CharField(blank=True, max_length=255)
    category = models.CharField(max_length=600, null=True, blank=True)
    date = models.DateField()
    end_date = models.DateField()
    description = models.TextField(blank=True, null=True)


    def __str__(self):
        return self.name

    class Meta:
        managed = True
        db_table = 'budget' 

class Input_Budget(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=355)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=500)
    date = models.DateField()
    end_date = models.DateField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        managed = True
        db_table = 'input_budget'               

class Income(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=355)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    source = models.CharField(max_length=500)
    date = models.DateField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        managed = True
        db_table = 'income' 

class outcome(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=355)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    source = models.CharField(max_length=500)
    date = models.DateField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        managed = True
        db_table = 'outcome'    
