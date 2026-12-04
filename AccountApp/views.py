from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor
# Create your views here.
#CRUD
#function based template
def home(request):
    return HttpResponse('<h1>Bonjour 3A17</h1>')

def doctorList(request):
    doctors=Doctor.objects.all()
    return render(request,'account/doctor_list.html', {'doctors':doctors})

#class based template
