from decimal import Decimal
from django.shortcuts import render,get_object_or_404,redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from django.db.models import Q
from .models import Product,Category,Order,OrderItem

def cart_data(request):
    cart=request.session.get('cart',{}); rows=[]; total=Decimal('0'); cleaned={}
    for pid,qty in cart.items():
        try: p=Product.objects.get(pk=int(pid),active=True)
        except (Product.DoesNotExist,ValueError): continue
        qty=max(1,min(int(qty),p.stock)) if p.stock else 0
        if qty:
            sub=p.price*qty; rows.append({'product':p,'quantity':qty,'subtotal':sub}); total+=sub; cleaned[str(p.id)]=qty
    request.session['cart']=cleaned
    return rows,total

def home(request):
    return render(request,'shop/home.html',{'featured':Product.objects.filter(active=True,featured=True)[:8],'latest':Product.objects.filter(active=True).order_by('-created_at')[:8],'categories':Category.objects.all()[:8]})
def catalog(request):
    products=Product.objects.filter(active=True); q=request.GET.get('q','').strip(); category=request.GET.get('category','')
    if q: products=products.filter(Q(name__icontains=q)|Q(description__icontains=q))
    if category: products=products.filter(category__slug=category)
    return render(request,'shop/catalog.html',{'products':products,'categories':Category.objects.all(),'q':q,'selected_category':category})
def product_detail(request,slug): return render(request,'shop/product_detail.html',{'product':get_object_or_404(Product,slug=slug,active=True)})
def add_to_cart(request,product_id):
    if request.method!='POST': return redirect('catalog')
    p=get_object_or_404(Product,pk=product_id,active=True)
    if p.stock<1: messages.error(request,'Ce produit est momentanément indisponible.')
    else:
        cart=request.session.get('cart',{}); cart[str(p.id)]=min(int(cart.get(str(p.id),0))+1,p.stock); request.session['cart']=cart; messages.success(request,'Produit ajouté au panier.')
    return redirect(request.POST.get('next') or 'cart')
def cart(request):
    rows,total=cart_data(request); return render(request,'shop/cart.html',{'rows':rows,'total':total})
def update_cart(request,product_id):
    if request.method=='POST':
        p=get_object_or_404(Product,pk=product_id); qty=max(0,int(request.POST.get('quantity',1))); cart=request.session.get('cart',{})
        if qty==0: cart.pop(str(p.id),None)
        else: cart[str(p.id)]=min(qty,p.stock)
        request.session['cart']=cart
    return redirect('cart')
def remove_from_cart(request,product_id):
    cart=request.session.get('cart',{}); cart.pop(str(product_id),None); request.session['cart']=cart; return redirect('cart')
def checkout(request):
    rows,total=cart_data(request)
    if not rows: messages.info(request,'Votre panier est vide.'); return redirect('catalog')
    if request.method=='POST':
        data=request.POST
        required=['full_name','phone','city','address']
        if any(not data.get(k,'').strip() for k in required): messages.error(request,'Veuillez remplir tous les champs obligatoires.')
        else:
            with transaction.atomic():
                order=Order.objects.create(user=request.user if request.user.is_authenticated else None,full_name=data['full_name'].strip(),phone=data['phone'].strip(),email=data.get('email','').strip(),city=data['city'].strip(),address=data['address'].strip(),payment_method=data.get('payment_method','delivery'),total=total)
                for row in rows:
                    p=Product.objects.select_for_update().get(pk=row['product'].pk)
                    if p.stock<row['quantity']:
                        order.delete(); messages.error(request,f'Stock insuffisant pour {p.name}.'); return redirect('cart')
                    OrderItem.objects.create(order=order,product=p,product_name=p.name,price=p.price,quantity=row['quantity']); p.stock-=row['quantity']; p.save()
                request.session['cart']={}
            return redirect('order_success',order_id=order.id)
    return render(request,'shop/checkout.html',{'rows':rows,'total':total})
def order_success(request,order_id):
    order=get_object_or_404(Order,pk=order_id)
    if order.user and order.user != request.user: return redirect('home')
    return render(request,'shop/order_success.html',{'order':order})
def register(request):
    form=UserCreationForm(request.POST or None)
    if request.method=='POST' and form.is_valid(): user=form.save(); login(request,user); return redirect('account')
    return render(request,'shop/register.html',{'form':form})
@login_required
def account(request): return render(request,'shop/account.html',{'orders':request.user.orders.order_by('-created_at')})
