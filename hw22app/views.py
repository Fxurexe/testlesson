from django.shortcuts import render, redirect
from django.contrib.auth import login
from .models import Categories, News
from django.contrib.auth.forms import User, UserCreationForm


# Create your views here.
def home_page(request):
    categories = Categories.objects.all()
    news = News.objects.all()
    context = {
        'categories': categories,
        'news': news,
    }
    return render(request, 'home.html' , context)

def register(request):
    if request.method == 'POST':
        userform = UserCreationForm(request.POST)
        if userform.is_valid():
            user = userform.save()
            login(request, user)
            return redirect("/")
    else:
        userform = UserCreationForm()
    context = {
        'form': userform,
    }
    return render(request, 'register.html', context)

