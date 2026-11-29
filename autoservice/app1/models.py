from django.db import models
from datetime import datetime

class Login(models.Model):
    email = models.EmailField(max_length=100, null=True)
    password = models.CharField(max_length=100, null=True)
    userType = models.CharField(max_length=100, null=True)

class Customer(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE,null=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    address = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    password = models.CharField(max_length=128)
    status = models.CharField(max_length=100, null=True, default="pending")

class Services(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE,null=True)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)

class DeliveryAgent(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE,null=True)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    address = models.CharField(max_length=100)
    password = models.CharField(max_length=128)
    status = models.CharField(max_length=100, null=True, default="pending")

class Exporter(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE,null=True)
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    address = models.CharField(max_length=100)

class ServiceRequest(models.Model):
    user = models.ForeignKey(Customer, on_delete=models.CASCADE,null=True)
    SId = models.ForeignKey(Services, on_delete=models.CASCADE,null=True)
    SERVICE_STATUS_CHOICES = [('pending', 'Pending'),('in_progress', 'In Progress'),('completed', 'Completed'),('cancelled', 'Cancelled'),]
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    car_model = models.CharField(max_length=100)
    license_plate = models.CharField(max_length=20)
    service_date = models.DateField()
    service_time = models.TimeField()
    description = models.TextField()
    address = models.CharField(max_length=100)
    status = models.CharField(max_length=20,choices=SERVICE_STATUS_CHOICES,default='pending')
    payment_status = models.CharField(max_length=20,choices=SERVICE_STATUS_CHOICES,default='pending')

class Vehicle(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    service = models.ForeignKey(Services, on_delete=models.CASCADE, null=True, blank=True)  # Service center
    vehiclename = models.CharField(max_length=100)  
    make_year = models.PositiveIntegerField() 
    price = models.DecimalField(max_digits=10, decimal_places=2)  
    agreed_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    description = models.TextField()  
    image = models.ImageField(upload_to='vehicle_images/', null=True, blank=True)  
    status = models.CharField(max_length=20, default='available')
    created_at = models.DateTimeField(default=datetime.now)


class Feedback(models.Model):
    user = models.ForeignKey(Customer, on_delete=models.CASCADE)
    feedback = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

class Spare(models.Model):
    eId = models.ForeignKey(Exporter, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)  
    part_number = models.CharField(max_length=50, unique=True) 
    description = models.TextField(blank=True) 
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='spare_parts/', blank=True, null=True)


class Chat(models.Model):
    sellerid = models.ForeignKey(Services, on_delete=models.CASCADE)
    customerid = models.ForeignKey(Customer, on_delete=models.CASCADE)
    message = models.CharField(max_length=300)
    date = models.DateField(auto_now=True)
    time = models.CharField(max_length=100)
    utype = models.CharField(max_length=100)

class Order(models.Model):
    product = models.ForeignKey(Spare, on_delete=models.CASCADE)
    user = models.ForeignKey(Services, on_delete=models.CASCADE)
    name = models.CharField(max_length=50,null=True)
    phone = models.CharField(max_length=50,null=True)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    order_date = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(max_length=50, default='Pending')
    status = models.CharField(max_length=50, default='Pending')


class CartItem(models.Model):
    user = models.ForeignKey(Services, on_delete=models.CASCADE)
    product = models.ForeignKey(Spare, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, default='Pending')
    quantity = models.IntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)