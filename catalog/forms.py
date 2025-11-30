# catalog/forms.py

from django import forms
from .models import Instrumental

class InstrumentalForm(forms.ModelForm):
    class Meta:
        model = Instrumental
        fields = [
            'numero_catalogo', 
            'descricao', 
            'quantidade_total', 
            'comprimento_detalhe', 
            'localizacao', 
            'imagem_referencia'
        ]
        
        widgets = {
            'numero_catalogo': forms.TextInput(attrs={'class': 'form-control'}),
            'descricao': forms.TextInput(attrs={'class': 'form-control'}),
            'quantidade_total': forms.NumberInput(attrs={'class': 'form-control'}),
            'comprimento_detalhe': forms.TextInput(attrs={'class': 'form-control'}),
            'localizacao': forms.TextInput(attrs={'class': 'form-control'}),
        }