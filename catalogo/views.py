from django.shortcuts import render, get_object_or_404
from .models import Produto

# Create your views here.

def lista_produtos(request):
    produtos = Produto.objects.all()

    context = {
        'produtos': produtos,
    }

    return render(request, 'catalogo/lista.html', context)

def detalhe_produto(request, id):
    produto = get_object_or_404(Produto, id=id)

    context = {
        'produto': produto,
    }

    return render(request, 'catalogo/detalhe.html', context)