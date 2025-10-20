from django.db import models

# Create your models here.
class Autores(models.Model):
    nombre = models.CharField(max_length=100, primary_key=True)

class Libros(models.Model):
    titulo = models.CharField(max_length=100)
    sinopsis = models.TextField()
    autor = models.ForeignKey(Autores, on_delete=models.CASCADE)
    fecha_publicacion = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return self.titulo
    
    