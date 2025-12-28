from django.urls import path,include
from.import views  # from django.contrib import admin

urlpatterns = [
    path("",views.indexView,name='index'),  # index.html views
]
urlpatterns = [
    path("forms/",views.htmlform,name='htmlforms'),  # forms.html views 
]
