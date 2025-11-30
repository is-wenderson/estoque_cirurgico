# catalog/models.py

from django.db import models

class Instrumental(models.Model):
    # Campo para o número de catálogo ou identificação na lista (ex: 1, 2, 11)
    numero_catalogo = models.CharField(
        max_length=10, 
        unique=True, 
        verbose_name="Número de Catálogo"
    )

    # Descrição do instrumental (ex: CLAMP AÓRTICO DE ANEURISMA CURVO 30CM)
    descricao = models.CharField(
        max_length=255, 
        verbose_name="Descrição do Instrumental"
    )

    # Quantidade total no estoque (ex: 1, 2)
    quantidade_total = models.IntegerField(
        verbose_name="Quantidade Total em Estoque"
    )

    # Comprimento ou detalhe específico (ex: 30 CM, 25 CM, 19 CM)
    comprimento_detalhe = models.CharField(
        max_length=50, 
        blank=True, 
        null=True, 
        verbose_name="Comprimento/Detalhe"
    )

    # Campo para indicar a localização física (ex: Sala 1, Prateleira B)
    localizacao = models.CharField(
        max_length=100, 
        blank=True, 
        null=True, 
        verbose_name="Localização no Hospital"
    )
    
    # Campo para armazenar o nome do arquivo de imagem ou URL
    imagem_referencia = models.ImageField(
        upload_to='instrumentais_imagens/', 
        blank=True, 
        null=True, 
        verbose_name="Imagem de Referência"
    )

    class Meta:
        verbose_name = "Instrumental Cirúrgico"
        verbose_name_plural = "Instrumentais Cirúrgicos"

    def __str__(self):
        """Retorna a descrição como representação de string do objeto."""
        return self.descricao