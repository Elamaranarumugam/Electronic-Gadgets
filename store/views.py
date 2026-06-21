from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models.customer import Customer
from .models.product import Product
from .models.category import Category
from .models.cart import Cart


def home(request):

    category_id = request.GET.get('category')
    products = Product.objects.all()

    if category_id:
        products = products.filter(category_id=category_id)

    phone = request.session.get('phone')
    name = None
    totalitem = 0

    if phone:
        customer = Customer.objects.filter(phone=phone).first()
        if customer:
            name = customer.name

        totalitem = Cart.objects.filter(phone=phone).count()

    return render(request, 'home.html', {
        'products': products,
        'categories': Category.objects.all(),
        'name': name,
        'totalitem': totalitem
    })


def signup(request):

    if request.method == 'GET':
        return render(request, 'signup.html')

    name = request.POST.get('name')
    mobile = request.POST.get('mobile')

    error_message = None

    if not name:
        error_message = "Name is required"
    elif not mobile:
        error_message = "Phone number is required"
    elif len(mobile) < 10:
        error_message = "Phone number must be 10 digits"

    if not error_message:
        Customer.objects.create(name=name, phone=mobile)
        messages.success(request, "Registered Successfully")
        return redirect('signup')

    return render(request, 'signup.html', {'error': error_message})


def login(request):

    if request.method == "POST":
        phone = request.POST.get("mobile")

        customer = Customer.objects.filter(phone=phone)

        if customer.exists():
            request.session['phone'] = phone
            request.session['username'] = customer[0].name
            return redirect('/store/home/')

        return render(request, "login.html", {"error": "Invalid Phone Number"})

    return render(request, "login.html")


def logout(request):
    request.session.flush()
    return redirect('login')


def productdetail(request, pk):

    product = get_object_or_404(Product, pk=pk)

    phone = request.session.get('phone')
    name = None
    totalitem = 0
    item_already_in_cart = False

    if phone:
        customer = Customer.objects.filter(phone=phone).first()
        if customer:
            name = customer.name

        totalitem = Cart.objects.filter(phone=phone).count()

        item_already_in_cart = Cart.objects.filter(
            product=product,
            phone=phone
        ).exists()

    return render(request, 'Productdetails.html', {
        'product': product,
        'item_already_in_cart': item_already_in_cart,
        'name': name,
        'totalitem': totalitem
    })
#  ADD TO CART

  

def add_to_cart(request):

    if request.method == "POST":

        phone = request.session.get('phone')

        product_id = request.POST.get('prod_id')

        product = get_object_or_404(Product, pk=product_id)

        Cart.objects.create(
            phone=phone,
            product=product,
            image=product.image,
            quantity=1,
            price=product.price
        )

        return redirect('show_cart')
    
#  SHOW CART
  
def show_cart(request):

    phone = request.session.get('phone')

    cart = Cart.objects.filter(phone=phone)

    totalitem = cart.count()


    total = 0

    for item in cart:
        total += item.quantity * item.product.price

    return render(request, 'show_cart.html', {
        'cart': cart,
        'total': total,
        'totalitem': totalitem

    })


def plus_cart(request, id):

    cart = get_object_or_404(Cart, id=id)

    cart.quantity += 1
    cart.save()

    return redirect('show_cart')


def minus_cart(request, id):

    cart = get_object_or_404(Cart, id=id)

    if cart.quantity > 1:
        cart.quantity -= 1
        cart.save()

    return redirect('show_cart')


def remove_cart(request, id):

    cart = get_object_or_404(Cart, id=id)

    cart.delete()

    return redirect('show_cart')


from .models.cart import Cart

def cart_count(request):

    totalitem = 0

    phone = request.session.get('phone')

    if phone:
        totalitem = Cart.objects.filter(phone=phone).count()

    return {'totalitem': totalitem}