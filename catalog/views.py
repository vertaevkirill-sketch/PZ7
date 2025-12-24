from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm, ProductImageFormSet

def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        formset = ProductImageFormSet(request.POST, request.FILES)
        if form.is_valid() and formset.is_valid():
            product = form.save()
            formset.instance = product
            formset.save()
            return redirect('product_list')  # ← ИЗМЕНЕНО!
    else:
        form = ProductForm()
        formset = ProductImageFormSet()
    return render(request, 'catalog/product_form.html', {
        'form': form, 'formset': formset
    })

def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        formset = ProductImageFormSet(request.POST, request.FILES, instance=product)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            return redirect('product_list')  # ← ИЗМЕНЕНО!
    else:
        form = ProductForm(instance=product)
        formset = ProductImageFormSet(instance=product)
    return render(request, 'catalog/product_form.html', {
        'form': form, 'formset': formset, 'product': product
    })

from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator  # ← ДОБАВЬ
from .models import Product
from .forms import ProductForm, ProductImageFormSet

# ... твои существующие views ...

def product_list(request):
    products = Product.objects.all().order_by('-id')
    paginator = Paginator(products, 10)  # 10 на странице
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'catalog/product_list.html', {
        'page_obj': page_obj
    })
