from django.urls import path
from .views import cache_data, cache_view, cache_sql, cache_template,trigger_tasks,heavy_function_view,products_list_no_cache,products_list_cached

urlpatterns = [
    path("cache-data/", cache_data),
    path("cache-view/", cache_view),
    path("cache-sql/", cache_sql),
    path("cache-template/", cache_template),
    path("trigger-tasks/", trigger_tasks, name="trigger_tasks"),
    path("heavy-function/", heavy_function_view, name="heavy_function"),
    path("products/", products_list_no_cache),
    path("cached-products/", products_list_cached),
]
