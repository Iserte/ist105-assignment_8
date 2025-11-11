from django.db import models

class Lease(models.Model):
    mac_address = models.CharField(max_length=17)
    dhcp_version = models.CharField(max_length=6)
    assigned_ip = models.CharField(max_length=50)
    lease_time = models.CharField(max_length=20)
    timestamp = models.DateTimeField()