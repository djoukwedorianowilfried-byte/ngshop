from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from decimal import Decimal

class Category(models.Model):
    name=models.CharField(max_length=100, unique=True)
    slug=models.SlugField(unique=True)
    description=models.TextField(blank=True)
    class Meta: verbose_name_plural='Catégories'
    def __str__(self): return self.name

class Product(models.Model):
    category=models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    name=models.CharField(max_length=180)
    slug=models.SlugField(unique=True)
    description=models.TextField()
    price=models.DecimalField(max_digits=12, decimal_places=0)
    old_price=models.DecimalField(max_digits=12, decimal_places=0, null=True, blank=True)
    image=models.ImageField(upload_to='products/', blank=True, null=True)
    stock=models.PositiveIntegerField(default=0)
    featured=models.BooleanField(default=False)
    active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name
    def get_absolute_url(self): return reverse('product_detail', args=[self.slug])
    @property
    def in_stock(self): return self.stock > 0

class Order(models.Model):
    STATUS=(('pending','En attente'),('confirmed','Confirmée'),('shipped','Expédiée'),('delivered','Livrée'),('cancelled','Annulée'))
    PAYMENT=(('delivery','Paiement à la livraison'),('momo','Mobile Money (à confirmer)'))
    user=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name='orders')
    full_name=models.CharField(max_length=160); phone=models.CharField(max_length=30)
    email=models.EmailField(blank=True); city=models.CharField(max_length=100); address=models.TextField()
    payment_method=models.CharField(max_length=20,choices=PAYMENT,default='delivery')
    status=models.CharField(max_length=20,choices=STATUS,default='pending')
    total=models.DecimalField(max_digits=12,decimal_places=0,default=0)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'Commande #{self.pk} - {self.full_name}'

class OrderItem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items')
    product=models.ForeignKey(Product,on_delete=models.SET_NULL,null=True)
    product_name=models.CharField(max_length=180)
    price=models.DecimalField(max_digits=12,decimal_places=0)
    quantity=models.PositiveIntegerField(default=1)
    def subtotal(self): return self.price*self.quantity
