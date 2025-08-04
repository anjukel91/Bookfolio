
from django.urls import path
from . import  views
from store.controller import authview,cart,wishlist,checkout,orders


urlpatterns = [
    path('home', views.home,name='home'),
    path('collections', views.collections,name='collections'),
    path('collections/<str:slug>', views.collectionsview, name='collectionsview'),
    path('collections/<str:cate_slug>/<str:prod_slug>', views.productview, name='productview'),




    path('register/',authview.register,name='register'),
    path('login/', authview.loginpage, name='loginpage'),
    path('logout/', authview.logoutpage, name='logout'),
    path('add-to-cart',cart.addtocart,name='add-to-cart'),
    path('cart',cart.viewcart,name='cart'),
    path('update_cart',cart.updatecart,name='update_cart'),
    path('delete-cart-item',cart.deletecartitem,name='delete-cart-item'),
    path('wishlist',wishlist.index,name='wishlist'),

    path('add-to-wishlist/', wishlist.addtowishlist, name='add-to-wishlist'),
    path('delete-wishlist-item',wishlist.deletewishlistitem,name='delete-wishlist-item'),
    path('checkout',checkout.index,name='checkout'),
    path('place-order',checkout.placeorder,name='place-order'),
    path('proceed-to-pay/',checkout.razorpaycheck,name='proceed-to-pay'),
    # path('checkout/', checkout.checkout, name='checkout'),
    path('orders/', orders.my_order, name='orders'),
    path('view-order/<str:t_no>',orders.view_order,name='orderview'),


]

