from django.db import models
from django.contrib.auth.models import User


class Attendance(models.Model):

    STATUS = (

        ('Hadir', 'Hadir'),
        ('Izin', 'Izin'),
        ('Sakit', 'Sakit'),
        ('Alfa', 'Alfa'),

        ('Pending Izin', 'Pending Izin'),

    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    tanggal = models.DateField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS
    )

    approved = models.BooleanField(
        default=False
    )

    def __str__(self):

        return self.user.username