from django.urls import path
from .views import test_api, analyze, home

urlpatterns = [
    path('', home),          #  FIRST
    path('test/', test_api),
    path('analyze/', analyze),

]