from django.shortcuts import render,redirect
from django.contrib import messages
from store.models import User, Product,Cart,Wishlist,Profile,Order,OrderItem
from django.contrib.auth.decorators import login_required
from django.http.response import JsonResponse
import random




def index(request):
    rawcart =Cart.objects.filter(user=request.user)
    for item in rawcart:
        if item.product_qty > item.product.quantity:
            Cart.objects.delete(id=item.id)

    cartitems =Cart.objects.filter(user=request.user)
    total_price = 0
    for item  in cartitems:
        total_price = total_price+item.product.selling_price * item.product_qty

    context={'cartitems':cartitems,'total_price':total_price}
    return render(request,"store/checkout.html",context)





@login_required(login_url='loginpage')
# def placeorder(request):
#     print("Place order view called")  # Debug
#     #Check if request is POST
#     if(request.method=='POST'):
#
#         #Get the current user
#         currentuser=User.objects.filter(id=request.user.id).first()
#
#         #Save name if not already provided,If the user’s name is not set, it’s updated from the form data.
#         if not currentuser.first_name:
#             currentuser.first_name=request.POST.get('firstname')
#             currentuser.last_name=request.POST.get('lastname')
#             currentuser.save()
#
#         #Checks if the user has a Profile entry.
#         if not Profile.objects.filter(user=request.user):
#             # Create empty Profile object (not saved yet)
#             userprofile=Profile()
#             userprofile.user=request.user
#             userprofile.phone=request.POST.get('phone')
#             userprofile.address=request.POST.get('address')
#             userprofile.city=request.POST.get('city')
#             userprofile.state=request.POST.get('state')
#             userprofile.country=request.POST.get('country')
#             userprofile.pincode=request.POST.get('pin')
#             userprofile.save()
#
#
#
#             neworder=Order()
#             neworder.user=request.user
#             neworder.fname=request.POST.get('firstname')
#             neworder.lname=request.POST.get('lastname')
#             neworder.email=request.POST.get('email')
#             neworder.phone=request.POST.get('phone')
#             neworder.city=request.POST.get('city')
#             neworder.state=request.POST.get('state')
#             neworder.country=request.POST.get('country')
#             neworder.pincode=request.POST.get('pin')
#
#             neworder.payment_mode=request.POST.get('paytment_mode')
#             neworder.payment_id=request.POST.get('paytment_mode')
#
#
#             #Retrieves the user's cart items and calculates the total order price.
#             cart = Cart.objects.filter(user=request.user)
#             cart_total_price = sum(item.product.selling_price * item.product_qty for item in cart)
#             neworder.total_price = cart_total_price
#
#             #Generates a random tracking number with the prefix "Bookfolio".Ensures it is unique.
#             trackno = "Bookfolio" + str(random.randint(1111111, 9999999))
#             while Order.objects.filter(tracking_no=trackno).exists():
#                 trackno = "Bookfolio" + str(random.randint(1111111, 9999999))
#
#
#             #Assigns the tracking number and saves the order.
#             neworder.tracking_no=trackno
#             neworder.save()
#             print("Order saved with ID:", neworder.id)
#
#             for item in cart:
#                 OrderItem.objects.create(
#                     order=neworder,
#                     product=item.product,
#                     price=item.product.selling_price,
#                     quantity=item.product_qty
#                 )
#
#                 orderproduct = Product.objects.filter(id=item.product_id).first()
#                 orderproduct.quantity -= item.product_qty
#                 orderproduct.save()
#
#             Cart.objects.filter(user=request.user).delete()
#             messages.success(request, "Your order has been placed successfully!")
#
#             payMode = request.POST.get('payment_mode')
#             if payMode == "Paid by Razorpay":
#                 return JsonResponse({'stats': 'your order has been placed successfully!!!'})
#
#     return redirect('/')
#
# def checkout(request):
#     userprofile = None
#     if request.user.is_authenticated:
#         try:
#             userprofile = Profile.objects.get(user=request.user)
#         except Profile.DoesNotExist:
#             userprofile = None

    #return render(request, 'store/checkout.html', {'userprofile': userprofile})


def placeorder(request):
    if request.method == "POST":
        currentuser=User.objects.filter(id=request.user.id).first()

        if not currentuser.first_name:
            currentuser.first_name = request.POST.get('firstname')
            currentuser.last_name=request.POST.get('lastname')
            currentuser.save()

        if not Profile.objects.filter(user=request.user):
            userprofile = Profile()
            userprofile.user=request.user
            userprofile.phone=request.POST.get('phone')
            userprofile.address = request.POST.get('address')
            userprofile.city = request.POST.get('city')
            userprofile.state = request.POST.get('state')
            userprofile.country = request.POST.get('country')
            userprofile.pincode = request.POST.get('pin')
            userprofile.save()

        neworder=Order()
        neworder.user=request.user
        neworder.fname=request.POST.get('firstname')
        neworder.lname = request.POST.get('lastname')
        neworder.email = request.POST.get('email')
        neworder.phone = request.POST.get('phone')
        neworder.address = request.POST.get('address')
        neworder.city = request.POST.get('city')
        neworder.state = request.POST.get('state')
        neworder.country = request.POST.get('country')
        neworder.pincode = request.POST.get('pin')

        neworder.payment_mode=request.POST.get('payment_mode')
        neworder.payment_id = request.POST.get('payment_mode')

        cart=Cart.objects.filter(user=request.user)
        cart_total_price=sum(item.product.selling_price * item.product_qty for item in cart)
        neworder.total_price=cart_total_price
        trackno="Bookfolio"+str(random.randint(1111111,9999999))
        while Order.objects.filter(tracking_no=trackno).exists():
            trackno="Bookfolio" +str(random.randint(1111111,9999999))

        neworder.tracking_no=trackno
        neworder.save()


        #for clearing Cart
        for item in cart:
            OrderItem.objects.create(
                order=neworder,
                product=item.product,
                price=item.product.selling_price,
                quantity=item.product_qty
            )

            orderproduct=Product.objects.filter(id=item.product_id).first()
            orderproduct.quantity -= item.product_qty
            orderproduct.save()

        Cart.objects.filter(user=request.user).delete()
        messages.success(request,"Your order has been placed successfully!")

        payMode=request.POST.get('payment_mode')
        if payMode == "Paid by Razorpay":
            return JsonResponse({'status':'your order has been placed successfully!!!'})

    return redirect('orders/')




@login_required(login_url='loginpage')


def razorpaycheck(request):
    cart=Cart.objects.filter(user=request.user)
    total_price = 0
    for item in cart:

        total_price+=item.product.selling_price*item.product_qty

    return JsonResponse({'total_price':total_price})