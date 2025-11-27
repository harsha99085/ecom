from django.contrib import admin

from .product import Product
from .category import Category
from .customers import Customer

class productinfo(admin.ModelAdmin):
    list_display=['name','category','price']

class categoryinfo(admin.ModelAdmin):
    category_list=['name']


admin.site.register(Product,productinfo)
admin.site.register(Category,categoryinfo)
admin.site.register(Customer)
# Register your models here.
