from django.shortcuts import render,redirect
from django.views import View




# Create your views here.

class Home(View):
    def get(self,request):
        return render(request,"home.html")

from app1.models import Employee
from app1.forms import Addrecordsform
class Addrecords(View):
    def get(self,request):
        form_instance = Addrecordsform()
        context = {'form': form_instance}
        return render(request,"addrecords.html",context)





    def post(self, request):
     form_instance = Addrecordsform(request.POST, request.FILES)
     if form_instance.is_valid():
        print(request.POST)
        print(request.FILES)

        form_instance.save()

        return render(request,"addrecords.html")


class Viewrecords(View):
    def get(self,request):

        e= Employee.objects.all()
        context = {'employee': e}
        return render(request,"viewrecords.html",context)

# class Delete(View):
#     def get(self,request,i):
#         e = Employee.objects.get(id=i)
#         e.delete()
#         return redirect('home')
