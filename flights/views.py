from django.shortcuts import render, redirect
from django.db.models import Avg, Count
from .models import Flight
from .forms import FlightForm

# Create your views here.

def home(request):
    return render(request, 'home.html')

# Crear vuelo
def flight_create(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('flight_list')
    else:
        form = FlightForm()
    return render(request, 'flight_form.html', {'form': form})

# Listar vuelos
def flight_list(request):
    flights = Flight.objects.all().order_by('price')
    return render(request, 'flight_list.html', {'flights': flights})

# Estadísticas de vuelos
def flight_stats(request):
    counts = Flight.objects.values('type').annotate(total=Count('id'))
    national_count = next((c['total'] for c in counts if c['type'] == Flight.NATIONAL), 0)
    international_count = next((c['total'] for c in counts if c['type'] == Flight.INTERNATIONAL), 0)

    national_avg = Flight.objects.filter(type=Flight.NATIONAL).aggregate(avg=Avg('price'))['avg']

    context = {
        'national_count': national_count,
        'international_count': international_count,
        'national_avg': national_avg,
    }
    return render(request, 'flight_stats.html', context)
