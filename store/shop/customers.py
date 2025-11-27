from django.db import models

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobilenumber = models.CharField(max_length=10)
    password = models.CharField(max_length=200)

    def isexist(self):
        return Customer.objects.filter(email=self.email).exists()

    @staticmethod
    def getemail(email):
        try:
            return Customer.objects.get(email=email)
        except Customer.DoesNotExist:
            return None
