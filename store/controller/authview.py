from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from store.forms import CustomUserForm


def register(request):
    form = CustomUserForm()
    if request.method == "POST":
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registered Successfully! Login to continue!")
            return redirect('/login')
    context = {'form': form}
    return render(request, "store/auth/register.html", context)


# User visits /register/ via GET → shows empty form.
#
# User submits form via POST → instantiates form with data.
#
# form.is_valid() is called →
#
# If valid: saves model, flashes success message, and redirects to /login.
#
# If invalid: rerenders page with errors visible.


def loginpage(request):
    if request.user.is_authenticated:
        messages.warning(request, "You are already logged in..!!")
        return redirect('/')

    else:
        if request.method == "POST":
            name = request.POST.get("Username")
            passwd = request.POST.get("Password")
            user = authenticate(request, username=name, password=passwd)
            if user is not None:
                login(request, user)
                messages.success(request, "Logged in successfully")
                return redirect("/")
            else:
                messages.error(request, "Invalid username or password")
                return redirect("/login")
        else:
            return render(request, "store/auth/login.html")


# Authenticated users skip the login page altogether.
#
# POST requests trigger credential verification:
#
# ✅ Valid credentials → user logs in, sees a success message, then redirected home.
#
# ❌ Invalid credentials → user sees an error and is redirected back.
#
# GET requests simply display the login form.


def logoutpage(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request, "Logged out successfully")

    return redirect('/')