from django.contrib import admin
from .models import Category, Product, Order, OrderItem
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin): list_display=('name','slug'); prepopulated_fields={'slug':('name',)}
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin): list_display=('name','category','price','stock','active','featured'); list_filter=('active','featured','category'); search_fields=('name','description'); prepopulated_fields={'slug':('name',)}
class OrderItemInline(admin.TabularInline): model=OrderItem; extra=0; readonly_fields=('product_name','price','quantity')
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin): list_display=('id','full_name','phone','total','status','created_at'); list_filter=('status','payment_method','created_at'); search_fields=('full_name','phone'); inlines=[OrderItemInline]
