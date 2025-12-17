from django.shortcuts import render
from django.http import JsonResponse
# Create your views here.
def movieDetails(request):
    movie=request.GET.get("movie","Akhanda-2")
    show=request.GET.get("showtime","6pm")
    cost=request.GET.get("ticket_cost",250)
    tickets=request.GET.get("tickets",5)
    price=request.GET.get("total_price",1000)
    info=({"movie":movie,"showtime":show,"ticket_cost":cost,"total_no_of_tickets":tickets,"total_price":price})
    return JsonResponse({"status":"success","data":info})
