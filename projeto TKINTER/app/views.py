from django.shortcuts import render, get_object_or_404
from .models import Produto

# View para listar produtos de tecnologia
def produtos_tecnologia(request):
    produtos = Produto.objects.filter(descricao__icontains='tecnologia')
    context = {'produtos': produtos}
    return render(request, 'app/produtos_tecnologia.html', context)

# View para listar produtos de vestuario
def produtos_vestuario(request):
    produtos = Produto.objects.filter(descricao__icontains='vestuário')
    context = {'produtos': produtos}
    return render(request, 'app/produtos_vestuario.html', context)

# View para mostrar detalhes do produto
def produto_detalhe(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    context = {'produto': produto}
    return render(request, 'app/produto_detalhe.html', context)
