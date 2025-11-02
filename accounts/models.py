from django.db import models

class Role(models.Model):
    Role_Choises=[
        ("admin","Admin"),
        ("user","User")
    ]
    name=models.CharField(max_length=18 , choises=Role_Choises , unique=True)

class Users(models.Model):
    name=models.CharField(max_length=67)
    email=models.EmailField(unique=True)
    role=models.ForeignKey(Role , on_delete=models.CASCADE , related_name=users)