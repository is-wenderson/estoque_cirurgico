# catalog/admin.py

from django.contrib import admin
from .models import Instrumental

# 1. Defina como o modelo será exibido no Admin (opcional, mas recomendado)
class InstrumentalAdmin(admin.ModelAdmin):
    # Lista de colunas a serem exibidas na lista de instrumentos
    list_display = ('numero_catalogo', 'descricao', 'quantidade_total', 'localizacao')
    # Adiciona uma barra de pesquisa
    search_fields = ('numero_catalogo', 'descricao')
    # Adiciona filtros laterais
    list_filter = ('localizacao',)

# 2. Registra o modelo no painel de administração
admin.site.register(Instrumental, InstrumentalAdmin)