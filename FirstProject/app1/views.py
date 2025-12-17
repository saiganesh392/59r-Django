from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
 

# Create your views here.
def view1(request):
    return HttpResponse("Hello World, I am from view1")
def view2(request):
    return HttpResponse("Hello World, I am from view2")
def view3(request):
    return HttpResponse("Hello World, I am from view3")
def view4(request):
    return JsonResponse({"name":"Ganesh","message":"Hello world"})
def view5(request):
    return JsonResponse({"Status":"Success","response":"Welcome"})
def personInfo(request):
    name=request.GET.get("name","Ganesh")
    city=request.GET.get("city","hyd")
    role=request.GET.get("role","Student")
    info=({"name":name,"city":city,"role":role})
    return JsonResponse({"status":"success","data":info})
def temp1(request):
    return render(request,"./sample.html")
def temp2(request):
    return render(request,"./second.html")