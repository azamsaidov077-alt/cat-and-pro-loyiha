from django.shortcuts import render
from app1.models import *

def category(request, pk=None):
    categories = Category.objects.all()
    products = None
    selected_category = None

    if pk:
        selected_category = Category.objects.get(category_id=pk)
        products = Products.objects.filter(category_id=selected_category)

    context = {
        'categories': categories,
        'selected_category': selected_category,
        'products': products,
    }
    return render(request, 'category.html', context)
