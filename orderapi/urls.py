from django.urls import path
from . import views
# urls
urlpatterns = [
    path ('product', views.all_Product, name = 'Home/' ),
    
]