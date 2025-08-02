"""
URL configuration for coffe_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from coffe_app import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('about',views.about),
    path('service',views.service),
    path('menu',views.menu),
    path('contact',views.contact),
    path('Login',views.login,name='login'),
    path('registration',views.Register),
    path('userhome',views.userhome),
    path('adminhome',views.adminhome),
    path('product',views.product),
    path('display',views.admin_display),
    path('upd/<int:id>',views.updatepro),
    path('del/<int:id>',views.delete),
    path('userproduct',views.userpro),
    path('addtocart/<int:id>',views.addcart),
    path('cart',views.viewcart),
    path('incre/<int:id>',views.incre,name='incre'),
    path('decr/<int:id>',views.decr),
    path('remove_from_cart/',views.remove_from_cart,name='remove_from_cart'),
    path('addtowishlist/<int:id>',views.addwishlist),
    path('wishlist',views.view_wishlist),
    path('remove_from_wishlist/<int:cart_id>',views.remove_from_wishlist,name='remove_from_wishlist'),
    path('checkout',views.checkout),
    path('place_order',views.place_order,name='place_order'),
    path('order_details', views.order_details, name='order_details'),
    path('payment_success', views.payment_success, name='payment_success'),
    path('user_details',views.user_data,name='user_details'),
    path('admin_order_view', views.admin_order_view, name='admin_order_view'),
    path('admin_order_detail/<int:order_id>', views.admin_order_detail, name='admin_order_detail'),
    path('update_order_status/<int:order_id>', views.update_order_status, name='update_order_status'),
    path('profile',views.profile,name='profile'),
    path('forgot', views.forgot_password,name='forgot'),




    path('logout',views.logout),
]

if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)