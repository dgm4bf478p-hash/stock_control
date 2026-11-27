import logging

from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProductForm
from .models import Product

logger = logging.getLogger(__name__)


def product_list(request):
    products = Product.objects.all()
    return render(request, "stock/product_list.html", {"products": products})


def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            logger.info(
                "Тауар сәтті тіркелді: id=%s, қалдық=%s",
                product.pk,
                product.quantity,
            )
            if product.is_low:
                logger.warning(
                    "Қор аз: id=%s, қалдық=%s, шек=%s",
                    product.pk,
                    product.quantity,
                    product.min_quantity,
                )
            return redirect("product_list")
        logger.warning("Тауар формасы тексеруден өтпеді")
    else:
        form = ProductForm()
    return render(request, "stock/product_form.html", {"form": form, "title": "Жаңа тауар"})


def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    old_quantity = product.quantity
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            product = form.save()
            logger.info("Тауар жаңартылды: id=%s", product.pk)
            if product.quantity < old_quantity:
                logger.warning(
                    "Тауар қоры азайды: id=%s, %s -> %s, шек=%s",
                    product.pk,
                    old_quantity,
                    product.quantity,
                    product.min_quantity,
                )
            return redirect("product_list")
        logger.warning("Тауар формасы тексеруден өтпеді")
    else:
        form = ProductForm(instance=product)
    return render(request, "stock/product_form.html", {"form": form, "title": "Тауарды өзгерту"})
