from django.shortcuts import render,redirect
from django.contrib import messages
from store.models import User, Product,Cart,Wishlist,Profile,Order,OrderItem
from django.contrib.auth.decorators import login_required
from django.http.response import JsonResponse


def my_order(request):
    order=Order.objects.filter(user=request.user)
    context={'order':order}

    return render(request,'store/orders.html',context)


def view_order(request,t_no):
    order=Order.objects.filter(user=request.user,tracking_no=t_no).first()
    orderitem=OrderItem.objects.filter(order=order)
    context={'order':order,'orderitem':orderitem}
    return render(request,'store/orderitem.html',context)
