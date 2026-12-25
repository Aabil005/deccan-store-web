from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from .models import Order, OrderItem, Product

def product_list(request):
    query = request.GET.get("q", "").strip()
    products = Product.objects.all().order_by("-created_at")
    if query:
        products = products.filter(name__icontains=query)
    return render(request, "shop/product_list.html",
                  {"products": products, "query": query})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "shop/product_detail.html", {"product": product})

def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get("cart", {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session["cart"] = cart
    messages.success(request, f"{product.name} added to cart.")
    return redirect("cart")

def cart_view(request):
    cart = request.session.get("cart", {})
    items, total = [], 0
    for pk, qty in cart.items():
        product = Product.objects.filter(pk=pk).first()
        if product:
            subtotal = product.price * qty
            items.append({"product": product, "quantity": qty, "subtotal": subtotal})
            total += subtotal
    return render(request, "shop/cart.html", {"items": items, "total": total})

@transaction.atomic
def checkout(request):
    cart = request.session.get("cart", {})
    if not cart:
        return redirect("product_list")
    if request.method == "POST":
        order = Order.objects.create(
            customer_name=request.POST["name"],
            phone=request.POST["phone"],
            address=request.POST["address"])
        for pk, qty in cart.items():
            product = Product.objects.select_for_update().get(pk=pk)
            if product.stock < qty:
                messages.error(request, f"Only {product.stock} x {product.name} left.")
                order.delete()
                return redirect("cart")
            product.stock -= qty
            product.save()
            OrderItem.objects.create(order=order, product=product,
                                     quantity=qty, unit_price=product.price)
        request.session["cart"] = {}
        return render(request, "shop/order_success.html", {"order": order})
    return render(request, "shop/checkout.html")
