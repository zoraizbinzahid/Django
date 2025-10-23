from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    # return HttpResponse("Hello, welcome to Zoraiz!")
    return render(request, 'website/index.html')

def about(request):
    # return HttpResponse("Hello, welcome to Zoraiz's about page!")
    return render(request, 'website/about.html')

def contact(request):
    # return HttpResponse("Hello, welcome to Zoraiz's contact page!")
    return render(request, 'website/contact.html')