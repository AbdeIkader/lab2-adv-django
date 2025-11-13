from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.core.cache import cache
from django.views.decorators.cache import cache_page
from .models import Product
import time
# app/views.py
from django.http import HttpResponse
from .tasks import heavy_task_1, heavy_task_2

# ---------------------------
# 1) Cache Data manually
# ---------------------------
def cache_data(request):
    data = cache.get("my_data")

    if data is None:
        data = {"message": "This data is cached manually", "time": time.time()}
        cache.set("my_data", data, timeout=30)  # Cache 30 sec

    return render(request, "home.html", {"data": data})


# ---------------------------
# 2) Cache the entire view
# ---------------------------
@cache_page(20)  # cache for 20 seconds
def cache_view(request):
    now = time.time()
    return render(request, "home.html", {"view_time": now})


# ---------------------------
# 3) Cache SQL Query results
# ---------------------------
def cache_sql(request):
    products = cache.get("products_sql")

    if products is None:
        products = list(Product.objects.all().values())  # heavy query
        cache.set("products_sql", products, timeout=40)

    return render(request, "home.html", {"products": products})


# ---------------------------
# 4) Template Fragment Caching
# ---------------------------
def cache_template(request):
    now = time.time()
    return render(request, "home.html", {"template_time": now})





def trigger_tasks(request):
    heavy_task_1.delay()
    heavy_task_2.delay(1_000_000)

    return HttpResponse("Background tasks started! Check Celery worker logs.")





def heavy_function():
    print("Calculating heavy function...")
    time.sleep(5)
    return "Very heavy result!"


def heavy_function_view(request):
    cache_key = "heavy_function_result"
    result = cache.get(cache_key)

    if result is None:
        result = heavy_function()
        cache.set(cache_key, result, 60) 
    else:
        print("Result from cache!")

    return render(request, "heavy_function.html", {"result": result})


def products_list_no_cache(request):
    products = Product.objects.all()
    return render(request, "products_list.html", {"products": products})

def products_list_cached(request):
    cache_key = "products_list"
    
    products = cache.get(cache_key)  
    
    if products is None:
        print("DB Query Executed")    
        products = list(Product.objects.all())
        cache.set(cache_key, products, 60) 
    else:
        print("Loaded from Cache")   

    return render(request, "products_list.html", {"products": products})


from django.views.decorators.cache import cache_page

@cache_page(60 * 5) 
def products_page_full_cache(request):
    products = Product.objects.all()
    return render(request, "products_list.html", {"products": products})
