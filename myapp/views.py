
from django.shortcuts import render
from store.models import Customer , Product 
from django.db.models import Count
from django.contrib.contenttypes.models import ContentType
from tags.models import TaggedItem

# Create your views here.

def index(request):
    context = {
        'customers': Customer.objects.annotate(orders_count=Count('order')).all(),
        'products': Product.objects.all(),
       
    }

    return render(request, 'index.html', context)
