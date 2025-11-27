from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from .models import Product, Category, Customer

#home
def home(request):
    Products = Product.objects.all()
    categories = Category.objects.all()
    categoryId = request.GET.get('category')

    if categoryId:
        Products = Product.get_category_id(categoryId)

    data = {'products': Products, 'category': categories}
    return render(request, 'index.html', data)

#signup
def Signup(request):
    if request.method == 'GET':
        return render(request, 'signup.html')

    fn = request.POST.get('fn')
    ln = request.POST.get('ln')
    email = request.POST.get('email')
    mobile = request.POST.get('mobile')
    password = request.POST.get('password')

    customerdata = Customer(
        first_name=fn,
        last_name=ln,
        email=email,
        mobilenumber=mobile,
        password=make_password(password)
    )

    error_msg = None

    if not fn:
        error_msg = "First name not found"
    elif not ln:
        error_msg = "Last name not found"
    elif not email:
        error_msg = "Email not found"
    elif not mobile:
        error_msg = "Enter correct mobile number"
    elif customerdata.isexist():
        error_msg = "This email already exists"

    if not error_msg:
        customerdata.save()
        return render(request, 'signup.html', {'successmsg': "Account created successfully"})

    return render(request, 'signup.html', {'error': error_msg})

#login

def login(request):
    if request.method == 'GET':
        return render(request, 'login.html')

    email = request.POST.get('email')
    password = request.POST.get('password')

    user = Customer.getemail(email)

    if user:
        if check_password(password, user.password):
            return redirect('/')
        else:
            return render(request, 'login.html', {'error': "Password incorrect"})

    return render(request, 'login.html', {'error': "Email not found"})
