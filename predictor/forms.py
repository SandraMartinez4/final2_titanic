from django import forms
CLASS_CHOICES = [(1,'Primera'),(2,'Segunda'),(3,'Tercera')]
class PassengerForm(forms.Form):
    name = forms.CharField(max_length=100, required=False)
    age = forms.FloatField(required=True)
    pclass = forms.ChoiceField(choices=CLASS_CHOICES)
    weight = forms.FloatField(required=False)
    fare = forms.FloatField(required=True)
