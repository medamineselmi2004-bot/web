from django.urls import path
from . import views
urlpatterns = [
    #path(route,views.method,name)
    path('home/' , views.home , name="appaccount_home"),
    path('doctors/' , views.doctorList , name="appaccount_doctors")
]
