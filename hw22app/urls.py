from django.urls import path, include
from .views import home_page, register

urlpatterns = [
    path('', home_page,),
    path('register', register,)
]

