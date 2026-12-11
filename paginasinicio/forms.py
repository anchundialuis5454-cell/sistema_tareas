from django import forms
from django.forms import ModelForm
from .models import Tarea


class TareaForm(ModelForm):
    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'importante']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Escribe un título'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Escribe una descripción'
            }),
            'importante': forms.CheckboxInput(attrs={
                'class': 'form-check-input m-auto'
            }),
        }