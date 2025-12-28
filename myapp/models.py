from django.db import models

# Create your models here.

class Teacher(models.Model):
    FirstName = models.CharField(max_length=100)
    LastName  = models.CharField(max_length=100)
    Email = models.EmailField(max_length=50)
    Contact = models.CharField(max_length=50)
    
    # this is used for convert object into string
    def __str__(self) -> str:
        return self.FirstName + " " + self.LastName
    