from itertools import product

from django.contrib import admin

from app1.models import Category, Suppliers, Products


admin.site.register([Category,Products,Suppliers])
