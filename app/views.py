from django.shortcuts import render

# Create your views here.
def money(request):
    return render(request,'money.html')
def jspiders(request):
    return render(request,'jspiders.html')
def flipkarts(request):
    return render(request,'flipkarts.html')
def posters(request):
    return render(request,'posters.html')