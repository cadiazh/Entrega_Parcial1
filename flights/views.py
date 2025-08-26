from django.shortcuts import render, redirect
from .forms import FlightForm

def create_flight(request):
    if request.method == "POST":
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("list_flights") 
    else:
        form = FlightForm()
    return render(request, "flights/create.html", {"form": form})


def index(request):
    return render(request, 'flights/index.html')

def create_flight(request):
    return render(request, 'flights/placeholder.html', {'title': 'Registrar vuelos'})

def list_flights(request):
    return render(request, 'flights/placeholder.html', {'title': 'Listar vuelos'})

def stats(request):
    return render(request, 'flights/placeholder.html', {'title': 'Estadísticas de vuelos'})

