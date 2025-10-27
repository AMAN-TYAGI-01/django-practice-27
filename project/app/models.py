from django.db import models

# Create your models here.

class Practice(models.Model):
    pra_name=models.CharField(max_length=44)
    pra_email=models.EmailField()
    pra_img=models.ImageField(upload_to='image/')
    pra_res=models.FileField(upload_to='resume/')
    pra_psw=models.CharField(max_length=44)

    