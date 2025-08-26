from django import forms
from .models import Flight

class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ["name", "flight_type", "date", "price"]
        widgets = {
            "flight_type": forms.Select(),           
            "date": forms.DateInput(attrs={"type": "date"}),
            "price": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }
    def clean_name(self):
        name = self.cleaned_data.get("name", "").strip()
        if not name:
            raise forms.ValidationError("El nombre del vuelo es obligatorio.")
        return name

    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price is not None and price < 0:
            raise forms.ValidationError("El precio no puede ser negativo.")
        return price
