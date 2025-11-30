# catalog/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin 
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required # <-- NOVO: Importação para proteger a função

from .models import Instrumental
from .forms import InstrumentalForm 

# -----------------------------------------------------------
# 1. VIEW DE CONSULTA (LISTA_INSTRUMENTAIS)
# -----------------------------------------------------------
def lista_instrumentais(request):
    query = request.GET.get('q') 
    
    if query:
        instrumentais = Instrumental.objects.filter(
            Q(descricao__icontains=query) | Q(numero_catalogo__icontains=query)
        ).order_by('numero_catalogo')
    else:
        instrumentais = Instrumental.objects.all().order_by('numero_catalogo')
    
    context = {
        'instrumentais': instrumentais,
        'titulo': 'Catálogo de Instrumentais Cirúrgicos',
        'query': query
    }
    
    return render(request, 'catalog/catalogo.html', context)


# -----------------------------------------------------------
# 2. VIEWS DE GERENCIAMENTO (CRIAR/EDITAR/DELETAR)
# -----------------------------------------------------------

class InstrumentalCreateView(LoginRequiredMixin, CreateView):
    model = Instrumental
    form_class = InstrumentalForm
    template_name = 'catalog/instrumental_form.html'
    success_url = reverse_lazy('lista_instrumentais')

class InstrumentalUpdateView(LoginRequiredMixin, UpdateView):
    model = Instrumental
    form_class = InstrumentalForm
    template_name = 'catalog/instrumental_form.html'
    success_url = reverse_lazy('lista_instrumentais')

class InstrumentalDeleteView(LoginRequiredMixin, DeleteView):
    model = Instrumental
    template_name = 'catalog/instrumental_confirm_delete.html'
    success_url = reverse_lazy('lista_instrumentais')


# -----------------------------------------------------------
# 3. NOVO: VIEW DE AJUSTE RÁPIDO DE ESTOQUE
# -----------------------------------------------------------
@login_required 
def ajustar_estoque(request, pk, acao):
    """Ajusta a quantidade de estoque em +1 ou -1 para um item específico."""
    
    instrumental = get_object_or_404(Instrumental, pk=pk)
    
    if acao == 'add':
        # Aumenta a quantidade
        instrumental.quantidade_total += 1
    elif acao == 'remove':
        # Diminui a quantidade, garantindo que não seja negativa
        if instrumental.quantidade_total > 0:
            instrumental.quantidade_total -= 1
    
    instrumental.save()
    
    # Redireciona de volta para a página do catálogo
    return redirect('lista_instrumentais')