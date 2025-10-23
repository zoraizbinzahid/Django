from django import forms
from .models import CoffeeVariety



class CoffeeVarietyForm(forms.Form):
    coffee_variety = forms.ModelChoiceField(queryset=CoffeeVariety.objects.all(), label="Select Coffee Variety", widget=forms.Select(attrs={
            'class': 'w-full border border-amber-200 bg-white text-amber-900 text-lg rounded-xl py-3 px-4 shadow-sm focus:ring-2 focus:ring-amber-600 focus:border-amber-600 outline-none transition duration-200'
        }))
    