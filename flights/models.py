from django.db import models

# Create your models here.
class Flight(models.Model):
    national="Nacional"
    international="Internacional"
    FLIGHT_TYPE_CHOICES = [
        (national, 'Nacional'),
        (international, 'Internacional'),
    ]
    name=models.CharField(max_length=50)
    flight_type=models.CharField("tipo",max_length=15, choices=FLIGHT_TYPE_CHOICES)
    date=models.DateField("fecha")
    price=models.DecimalField("precio", max_digits=10, decimal_places=2)
    

    def __str__(self):
        return f"{self.name} - {self.flight_type} - {self.date}"
    