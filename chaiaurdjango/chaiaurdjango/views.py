from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    # return HttpResponse("Hello, world. You are at chai aur django Home page")
    return render(request, 'websites/index.html')

def about(request):
    # return HttpResponse("Hello, world. You are at chai aur django About page")
    return render(request, 'websites/about.html')

def contact(request):
    # return HttpResponse("Hello, world. You are at chai aur django Contact page")
    return render(request, 'websites/contact.html')