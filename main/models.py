from django.db import models




class Book(models.Model):
    title = models.CharField(max_length=200)
    auther =models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    pages = models.PositiveIntegerField()
    is_available =models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add = True)


    def __str__(self):
        return self.title



