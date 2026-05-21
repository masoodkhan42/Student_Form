from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.

class Registration(models.Model):
    fullname=models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=20)
    gender=models.CharField()
    address=models.TextField()

    def __str__(self):
        return  f"Student Name :  {self.fullname} "

    def clean(self):
        if len(self.fullname)<3:
            raise ValidationError("Name is too Short")

        if len(self.phone) != 11:
            raise ValidationError("Phone Number must be 11 digits") 
        if not self.phone.startswith("03") or self.phone.startswith("+92"):
            raise ValidationError("Phone Number start with 03 OR +92")
    

        

    