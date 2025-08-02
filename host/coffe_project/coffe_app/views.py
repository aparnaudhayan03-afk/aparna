from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.utils.crypto import get_random_string
from unicodedata import category

from .models import *
from django.contrib import messages
from django.http import JsonResponse


#from coffe_app.models import register_form


# Create your views here.
def index(re):
    return render(re,'index.html')
def about(re):
    return render(re,'about.html')
def service(re):
    return render(re,'service.html')
def menu(re):
    return render(re,'menu.html')
def contact(re):
    return render(re,'contact.html')
def Register(re):
    if re.method=='POST':
        a=re.POST['name']
        b=re.POST['email']
        c=re.POST['phone']
        d= re.POST['username']
        e= re.POST['password']
        f=re.POST['confirmpassword']
        if register_form.objects.filter(username=d).exists():
            messages.error(re,'Username Already Exists')
        elif  register_form.objects.filter(email=b).exists():
            messages.error(re,'email already exists')
        elif e!=f:
            messages.error(re,'password do not match')
        else:
            register_form.objects.create(name=a,email=b,phone=c,username=d,password=e)
            messages.success(re,'Registration Successfull')
            return redirect(index)
    return render(re,'registration.html')


def login(re):
    if re.method=='POST':
        d=re.POST['username']
        e=re.POST['password']
        try:
            data=register_form.objects.get(username=d)
            if data.password==e:
                re.session['userid']=d
                return redirect(userhome)
            else:
                messages.error(re,'Password does not match' )
        except:
            if d=='admin' and e=='admin123':
                re.session['adminid']=d
                return redirect(adminhome)
            else:
                messages.error(re, 'Password does not match')
    return render(re,'Login.html')
def adminhome(re):
    return render(re,'adminhome.html')
def userhome(re):
    return render(re, 'userhome.html',)
def product(re):
    if re.method == 'POST':
        a = re.POST['pro_name']
        b = int(re.POST['price'])
        c = re.POST['description']
        img = re.FILES['image']
        d=re.POST['category']
        Product.objects.create(pro_name=a, price=b, description=c,category=d,image=img).save()
        # return HttpResponse("Product added successfully")
    return render(re, 'product.html')

def add_category(re):
    data=Product.objects.all()
    categories=Product.objects.values_list('category',flat=True).distinct()
    return render(re,'product.html',{'data':data, 'categories':categories})
def admin_display(re):
    if 'adminid' in re.session:
        data=Product.objects.all()
        return render(re,'display.html',{'pro':data})
    return redirect(login)
def updatepro(re,id):
    data=Product.objects.get(pk=id)
    if re.method=='POST':
         a=re.POST['pro_name']
         b=int(re.POST['price'])
         c=re.POST['description']
         img = re.FILES['image']
         Product.objects.filter(pk=id).update(pro_name=a,price=b,description=c,image=img)
         return redirect(admin_display)
    return render(re,'update.html',{'data':data,})

def delete(re,id):
    pro=Product.objects.get(pk=id)
    pro.delete()
    return redirect(admin_display)

def userpro(re):
    category=re.GET.get('category')
    if category:
        data=Product.objects.filter(category=category)
    else:
        data=Product.objects.all()
    categories=Product.objects.values_list('category',flat=True).distinct()
    return render(re,'userproduct.html',{'data':data,'categories':categories})


def addcart(re,id):
    if 'userid' in re.session:
        user=register_form.objects.get(username=re.session['userid'])
        data=Product.objects.get(pk=id)
        if cart.objects.filter(pro_details=data,user_details=user).exists():
            d=cart.objects.get(pro_details=data,user_details=user)
            d.Quantity +=1
            d.save()
            messages.success(re,f"{data.pro_name} quantity increased in your cart")
            return redirect(userpro)
        else:
            cart.objects.create(pro_details=data, user_details=user, total_price=data.price).save()
            messages.success(re, f"{data.pro_name} added to your cart!")
            return redirect(userhome)

def viewcart(re):
    user=register_form.objects.get(username=re.session['userid'])
    data=cart.objects.filter(user_details=user)
    total=0
    Quantity=0
    for i in data:
        i.total_price=i.pro_details.price
        i.total_price = i.pro_details.price * i.Quantity
        print(i.total_price)
        total += i.total_price
        Quantity += 1
    return render(re, 'cart.html', {'products': data, 'total': total, 'Quantity': Quantity})
def incre(re,id):
    if 'userid' in re.session:
        data=cart.objects.get(pk=id)
        data.Quantity+=1
        data.total_price=data.Quantity * data.pro_details.price
        data.save()
        return redirect(viewcart)
    return redirect(userhome)


def decr(re,id):
    if 'userid' in re.session:
        data=cart.objects.get(pk=id)
        data.Quantity -=1
        data.total_price=data.Quantity * data.pro_details.price
        data.save()
        return redirect(viewcart)
    return redirect(userhome)



def remove_from_cart(re):
    if re.method=='POST':
        cart_id=re.POST.get('cart_id')
        try:
            cart_item=cart.objects.get(id=cart_id)
            user=cart_item.user_details
            cart_item.delete()
            all_items=cart.objects.filter(user_details=user)
            grand_total=sum(item.total_price for item in all_items)

            return JsonResponse({'success': True, 'grand_total': grand_total})
        except cart.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Item not found'})

def addwishlist(re,id):
    if 'userid' in re.session:
        user=register_form.objects.get(username=re.session['userid'])
        data=Product.objects.get(pk=id)
        if wish.objects.filter(product=data,user=user).exists():
            return redirect(userpro)
        else:
            wish.objects.create(product=data,user=user).save()
            return redirect(userpro)

def view_wishlist(re):
    user=register_form.objects.get(username=re.session['userid'])
    data=wish.objects.filter(user=user)
    return render(re,'wishlist.html',{'data':data})


# def remove_from_wishlist(request,cart_id):
#     if request.method == 'POST':
#         # cart_id = request.POST.get('cart_id')
#         try:
#             cart_item = wish.objects.get(id=cart_id, user=request.user)
#             cart_item.delete()
#
#             # Recalculate grand total if needed
#             all_items = wish.objects.filter(user=request.user)
#
#             # Make sure `total_price` exists; otherwise use item.product.price or similar
#             grand_total = sum(item.total_price for item in all_items)
#
#             return JsonResponse({'success': True, 'grand_total': grand_total})
#         except wish.DoesNotExist:
#             return JsonResponse({'success': False, 'error': 'Item not found'})
#     else:
#         return JsonResponse({'success': False, 'error': 'Invalid request method'})




def remove_from_wishlist(request, cart_id):
            cart_item = wish.objects.get(id=cart_id)
            cart_item.delete()
            return redirect(view_wishlist)  # Replace 'wishlist' with your wishlist page URL name





def checkout(re):
    if 'userid' not in re.session:
        return redirect('login')
    username=re.session['userid']
    user=register_form.objects.get(username=username)
    items=cart.objects.filter(user_details=user)
    total=sum(item.total_price for item in items)

    return render(re,'checkout.html',{'items':items,'total':total,'user':user})


import razorpay
def place_order(re):
    if 'userid' not in re.session:
        return redirect('login')
    username=re.session['userid']
    user=register_form.objects.get(username=username)
    items=cart.objects.filter(user_details=user)

    if not items:
        return HttpResponse("Cart is empty")
    total=sum(item.total_price for item in items)
    total_paise=int(total * 100)
    if re.method=='POST':
        address=re.POST['address']
        client = razorpay.Client(
            auth=("rzp_test_SROSnyInFv81S4", "WIWYANkTTLg7iGbFgEbwj4BM"))
        # Create Razorpay Order
        payment = client.order.create({
            'amount': total_paise,
            'currency': 'INR',
            'payment_capture': '1'
        })

        # Store in session for verification after payment
        re.session['order_data'] = {
            'user': username,
            'address': address,
            'total': total,
            'razorpay_order_id': payment['id']
        }

        return render(re, 'pay_now.html', {
            'payment': payment,
            'user': user,
            'items': items,
            'total': total,

        })

    return redirect('checkout')

from django.utils import timezone
from datetime import timedelta
def order_details(re):
    username=re.session['userid']
    user=register_form.objects.get(username=username)
    orders=Order.objects.filter(user=user).order_by('-date')
    q=re.GET.get('q','')
    status=re.GET.get('status','')
    date_filter=re.GET.get('date_filter','')

    if q:
        orders=orders.filter(id__icontains=q)
    if status:
        orders=orders.filter(status__iexact=status)
    if date_filter =='30':
        thirty_days_ago = timezone.now() - timedelta(days=30)
        orders = orders.filter(date__gte=thirty_days_ago)

    return render(re, 'order_details.html', {'orders': orders})

def payment_success(re):
        if 'order_data' not in re.session:
            return HttpResponse("Invalid session")
        data = re.session['order_data']
        user = register_form.objects.get(username=data['user'])
        items = cart.objects.filter(user_details=user)

        # Create Order
        order = Order.objects.create(
            user=user,

            address=data['address'],
            total_amount=data['total']
        )

        for item in items:
            OrderItem.objects.create(
                order=order,
                pro_details=item.pro_details,
                quantity=item.Quantity,
                price=item.pro_details.price
            )

        items.delete()
        del re.session['order_data']

        return render(re, 'order_success.html',{'order': order})

def user_data(re):
    data=register_form.objects.all()
    return render(re,'user_details.html',{'data':data})

def admin_order_view(re):
    orders = Order.objects.all().order_by('-date')
    return render(re, 'admin_order_view.html', {'orders': orders})


def admin_order_detail(re,order_id):
    order= Order.objects.get(id=order_id)
    return render(re, 'admin_order_detail.html', {'order': order})

def update_order_status(request, order_id):
    order= Order.objects.get(id=order_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        order.status = new_status
        order.save()
        messages.success(request, 'Order status updated.')
        return redirect('admin_order_detail', order_id=order.id)

def profile(re):
    user_id=re.session.get('userid')

    data = register_form.objects.get(username=user_id)

    return render(re, 'profile.html', {'data': data})

def forgot_password(re):
    if re.method=='POST':
        email=re.POST.get('email')
        try:
            user=register_form.objects.get(email=email)
        except:
            messages.info(re,"Email id not registered")
            return redirect(forgot_password)
        token=get_random_string(length=4)
        PasswordReset.objects.create(user_details=user,token=token)
        reset_link=f'http://127.0.0.1:8000/reset_password/{token}'
        try:
            send_mail("Reset your password",f'Click the link to reset your password:{reset_link}',
                      'settings.EMAIL_HOST_USER',[email],fail_silently=False)
            return render(re,'emailsent.html')
        except:
            messages.info(re, "Network connection failed")
            return redirect(forgot_password)

    return render(re, 'forgot.html')

def reset_password(re,token):
    print(token)
    password_reset=PasswordReset.objects.get(token=token)
    if re.method=='POST':
        new_password=re.POST.get('newpassword')
        repeat_password=re.POST.get('cpassword')
        if repeat_password==new_password:
            password_reset.user_details.password=new_password
            password_reset.user_details.save()
            #password_reset.delete()
            return redirect(login)
        return render(re,'reset_password.html',{'token':token})

def logout(re):
    if 'userid' in re.session or 'adminid'in re.session:
        re.session.flush()
        return redirect(login)
    return redirect(login)


