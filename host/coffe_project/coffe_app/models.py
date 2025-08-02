from django.db import models

# Create your models here.
class register_form(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField(unique=True)
    phone=models.IntegerField()
    username=models.CharField(max_length=20,unique=True)
    password=models.CharField(max_length=10)
class Product(models.Model):
    pro_name=models.CharField(max_length=100)
    price=models.IntegerField()
    description=models.CharField(max_length=100)
    category=models.CharField(max_length=100)
    image = models.ImageField(upload_to='product_images/',blank=True, null=True)
class cart(models.Model):
    pro_details=models.ForeignKey(Product,on_delete=models.CASCADE)
    user_details=models.ForeignKey(register_form,on_delete=models.CASCADE)
    Quantity=models.IntegerField(null=True,blank=True,default=1)
    total_price=models.IntegerField()

class wish(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    user=models.ForeignKey(register_form,on_delete=models.CASCADE)

class Order(models.Model):
    STATUS_CHOICES = [
        ('on the way', 'On the Way'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
        ('returned', 'Returned'),
    ]
    user = models.ForeignKey(register_form, on_delete=models.CASCADE)
    address = models.TextField()
    total_amount = models.FloatField()
    date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES, default='on the way')

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    pro_details = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.FloatField()

class PasswordReset(models.Model):
    user_details = models.ForeignKey(register_form,on_delete = models.CASCADE)
    token = models.CharField(max_length=255)

