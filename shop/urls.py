from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[
 path('',views.home,name='home'), path('catalogue/',views.catalog,name='catalog'), path('produit/<slug:slug>/',views.product_detail,name='product_detail'),
 path('panier/',views.cart,name='cart'), path('panier/ajouter/<int:product_id>/',views.add_to_cart,name='add_to_cart'), path('panier/modifier/<int:product_id>/',views.update_cart,name='update_cart'), path('panier/retirer/<int:product_id>/',views.remove_from_cart,name='remove_from_cart'),
 path('commande/',views.checkout,name='checkout'), path('commande/<int:order_id>/',views.order_success,name='order_success'),
 path('inscription/',views.register,name='register'), path('connexion/',auth_views.LoginView.as_view(template_name='shop/login.html'),name='login'), path('deconnexion/',auth_views.LogoutView.as_view(),name='logout'), path('mon-compte/',views.account,name='account'),
]
