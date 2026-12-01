from datetime import date
from django.db import models

class PITAirportTrainFact(models.Model):
    dateAdded = models.DateField(default=date.today)
    funFact = models.TextField(blank=True)

    def __str__(self):
        return f"{self.dateAdded}: {self.funFact[:40]}..."