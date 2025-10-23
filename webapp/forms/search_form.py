from django import forms
from django.forms import widgets


class SearchForm(forms.Form):
    search = forms.CharField(max_length=30, required=False, label="Найти",
                             widget=widgets.Input(attrs={'class': 'form-control'}))