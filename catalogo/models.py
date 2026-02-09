from django.db import models

# Create your models here.
class Produto(models.Model):
    nome = models.TextField(max_length=100)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    criado_em = models.DateTimeField(auto_now_add=True)