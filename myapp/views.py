from django.shortcuts import render

# Create your views here.

def indexView(request):  #index.html views
    return render(request,"app/index.html")

def htmlform(request):  #forms.html views
    return render(request,"app/forms.html")