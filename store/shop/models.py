from django.db import models
from .category import Category
from .product import Product
from .customers import Customer

# Create your models here.

__all__ = ['Category', 'Product', 'Customer']
