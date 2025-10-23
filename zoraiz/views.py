from django.shortcuts import render
from .models import CoffeeVariety, Store
from django.shortcuts import get_object_or_404
from .forms import CoffeeVarietyForm

# Create your views here.
def zoraiz(request):
    coffies = CoffeeVariety.objects.all()
    return render(request, 'zoraiz.html', {'coffies': coffies})

def coffee_detail(request, coffee_id):
    coffee = get_object_or_404(CoffeeVariety, pk=coffee_id)
    return render(request, 'coffee_details.html', {'coffee': coffee})

def coffee_store_view(request):
    stores = None
    if request.method == 'POST':
        form = CoffeeVarietyForm(request.POST)
        if form.is_valid():
            coffee_variety = form.cleaned_data['coffee_variety']
            Store.objects.filter(coffee_varieties=coffee_variety)
    else:
        form = CoffeeVarietyForm()
    return render(request, 'coffee_stores.html', {'stores': stores, 'form': form})
