from django.db import models

# Create your models here.

class Child(models.Model):
    name = models.CharField(max_length=100)
    age = models.DecimalField(max_digits=10,decimal_places=1)
    class_name = models.CharField(max_length=50)
    parent_phone = models.CharField(max_length=20,blank=True,null=True)

    def __str__(self):
        return self.name


class Activity(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Session(models.Model):
    child = models.ForeignKey(Child, on_delete=models.CASCADE)
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE)
    date = models.DateField()
    score = models.IntegerField()
    notes = models.TextField(blank=True)
    duration_minutes = models.IntegerField(null=True,blank=True)
    def __str__(self):
        return f"{self.activity.name} - {self.date}"
    
class Attendance(models.Model):
    child = models.ForeignKey(Child, on_delete=models.CASCADE)
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    present = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.child.name} - {self.session}"    
