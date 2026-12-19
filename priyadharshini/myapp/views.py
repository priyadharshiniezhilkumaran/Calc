from django.shortcuts import render
def home(request):
    return render(request,'myapp/calculator.html')
# Create your views here.
