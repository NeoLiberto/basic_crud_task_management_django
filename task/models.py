from django.db import models

# Create your models here.


class Task(models.Model):
    name = models.CharField("nom", max_length=100)
    date = models.DateField("date")
    status = models.BooleanField(default=False)

    def isCompleted(self):
        return self.status == True
