from django.db import models

# Create your models here.
class Book(models.Model) :
	title = models.CharField(max_length=200)
	image = models.ImageField(upload_to="image/")
	description = models.TextField(blank=True, default='')
	stock = models.PositiveIntegerField(default=0)
	price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
	
	
	def __str__(self) :
		return self.title
