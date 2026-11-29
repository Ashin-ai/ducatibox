from django.shortcuts import render,redirect,get_object_or_404
from.models import*
from django.contrib import messages

def home(request):
    return render(request,"index.html")

def userhome(request):
    return render(request,"user/userhome.html")

def servicehome(request):
    return render(request,"service/index-3.html")

def exporterhome(request):
    return render(request,"exporter/index-2.html")

def deliveryhome(request):
    return render(request,"delivery/deliveryhome.html")

def servicereg(request):
    if request.POST:  
        name = request.POST.get("name")
        address = request.POST.get("address")
        phone_number = request.POST.get("phone_number")  
        email = request.POST.get("email")
        password = request.POST.get("password")

        if Services.objects.filter(email=email).exists():
            messages.info(request, "Email already exists")
        else:
            user = Login.objects.create(email=email, password=password, userType='Service')
            ser = Services.objects.create(user=user,name=name,address=address,phone_number=phone_number,email=email,password=password)
            ser.save()
            messages.info(request, "Registration successful")
            return redirect('/login/') 

    return render(request, "serregister.html")

def customerreg(request):
    if request.method == "POST":  
        name = request.POST.get("name")
        address = request.POST.get("address")
        phone_number = request.POST.get("phone_number")  
        email = request.POST.get("email")
        password = request.POST.get("password")

        if Services.objects.filter(email=email).exists():
            messages.info(request, "Email already exists")
        else:
            user = Login.objects.create(email=email, password=password, userType='Customer')
            Customer.objects.create(
                user=user, name=name, address=address, phone_number=phone_number, email=email, password=password)
            messages.info(request, "Registration successful")
            return redirect('/login/') 

    return render(request, "custregister.html")

def deliveryreg(request):
    if request.method == "POST":  
        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        address = request.POST.get("address")
        phone_number = request.POST.get("phone_number")  
        email = request.POST.get("email")
        password = request.POST.get("password")

        if Services.objects.filter(email=email).exists():
            messages.info(request, "Email already exists")
        else:
            user = Login.objects.create(email=email, password=password, userType='Delivery Agent')
            DeliveryAgent.objects.create(
                user=user, firstname=firstname, lastname=lastname, address=address, phone_number=phone_number, email=email, password=password)
            messages.info(request, "Registration successful")
            return redirect('/login') 

    return render(request, "deliveryregister.html")

def exporterreg(request):
    if request.method == "POST":  
        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        address = request.POST.get("address")
        phone_number = request.POST.get("phone_number")  
        email = request.POST.get("email")
        password = request.POST.get("password")

        if Services.objects.filter(email=email).exists():
            messages.info(request, "Email already exists")
        else:
            user = Login.objects.create(email=email, password=password, userType='Exporter')
            Exporter.objects.create(
                user=user, firstname=firstname, lastname=lastname, address=address, phone_number=phone_number, email=email, password=password)
            messages.info(request, "Registration successful")
            return redirect('/login/') 

    return render(request, "exporterregister.html")

def login(request):
    if request.method == 'POST':
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Retrieve user
        user = Login.objects.filter(email=email,password=password).first()
        print(user, "###############################################################")
        if user:
            if user.password == password:
                print(f"User Type: {user.userType}")  # Print the user type for debugging
                
                if user.userType == "Exporter":
                    exp = Exporter.objects.filter(user=user).first()
                    if exp:
                            request.session['uid'] = exp.user_id
                            messages.success(request, "Login Successful")
                            return redirect("/exporterhome")
                    else:
                        messages.error(request, "service profile not found.")
                    return redirect('/login/')

                elif user.userType == "Service":
                    service = Services.objects.filter(user=user).first()
                    if service:
                        # if customer.status == "approved":
                            request.session['uid'] = service.user_id
                            messages.success(request, "Login Successful as Service Center")
                            return redirect('/servicehome')
                        # else:
                        #     messages.info(request, "Your account is pending approval.")
                    else:
                        messages.error(request, "service profile not found.")
                    return redirect('/login/')
                    
                elif user.userType == "Customer":
                    customer = Customer.objects.filter(user=user).first()
                    print(customer, "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")
                    if customer:
                        # if customer.status == "approved":
                            request.session['uid'] = customer.user_id
                            messages.success(request, "Login Successful as Customer")
                            return redirect('/userhome')
                        # else:
                        #     messages.info(request, "Your account is pending approval.")
                    else:
                        messages.error(request, "Customer profile not found.")
                    return redirect('/login/')

                elif user.userType == "Delivery Agent":
                    user_profile = DeliveryAgent.objects.filter(user=user).first()
                    if user_profile:
                        if user_profile.status == "approved":
                            request.session['uid'] = user_profile.id
                            messages.success(request, "Login Successful as Delivery Agent")
                            return redirect('/deliveryhome/')
                        else:
                            messages.info(request, "Your account is pending approval.")
                    else:
                        messages.error(request, "Delivery Agent profile not found.")
                    return redirect('/login/')

                else:
                    messages.error(request, "Invalid user type.")
                    return redirect('/login/')
            else:
                messages.error(request, "Incorrect password.")
                return redirect('/login/')
        else:
            messages.error(request, "Email not found.")
            return redirect('/login/')

    return render(request, 'login.html')

#____________________________________           SERVICES        ______________________________________________#

# def customer_approve(request):
#     cus=Customer.objects.all()
#     return render(request,"service/customerview.html",{'cus':cus})

# def accept(request):
#     id = request.GET.get("id")
#     user = Customer.objects.filter(id=id).first()
#     if user:
#         user.status = "approved"
#         user.save() 
#         messages.info(request,'Approved successfully')
#     return redirect('/customer_approve/')


# def reject(request):
#     id = request.GET.get("id")
#     user = Customer.objects.filter(id=id).first()
#     if user:
#         user.status = "rejected" 
#         user.save() 
#     messages.info(request,'User will Rejected Success')
#     return redirect('/customer_approve/')

def customer_rquest(request):
    uid = request.session.get("uid")
    SId = Services.objects.get(user=uid)
    app= ServiceRequest.objects.filter(SId=SId)
    return render(request,"service/request_service.html",{'app':app})

def approveservice_request(request):
    id = request.GET.get("id")
    user = ServiceRequest.objects.filter(id=id).first()
    if user:
        user.status = "approved"
        user.save() 
        messages.info(request,'Approved successfully')
    return redirect('/customer_rquest/')


def ser_vechile_list(request):
    if request.method == "POST":
        vechile_id = request.POST.get("vechile_id")
        agreed_price = request.POST.get("agreed_price")

        vechile = Vehicle.objects.filter(id=vechile_id).first()
        if vechile:
            vechile.agreed_price = agreed_price
            vechile.save()
    
    li = Vehicle.objects.all()
    return render(request, "service/shop_list.html", {'li': li})

def delivery_list(request):
    agtm = DeliveryAgent.objects.all()
    return render(request,"service/agent.html",{'agtm':agtm})


def acceptagent(request):
    id = request.GET.get("id")
    user = DeliveryAgent.objects.filter(id=id).first()
    if user:
        user.status = "approved"
        user.save() 
        messages.info(request,'Approved successfully')
    return redirect('/delivery_list/')

def completeser(request):
    id = request.GET.get("id")
    user = ServiceRequest.objects.filter(id=id).first()
    if user:
        user.status = "Completed"
        user.save() 
        messages.info(request,'Approved successfully')
    return redirect('/customer_rquest/')

def rejectagent(request):
    id = request.GET.get("id")
    user = DeliveryAgent.objects.filter(id=id).first()
    if user:
        user.status = "rejected" 
        user.save() 
    messages.info(request,'User will Rejected Success')
    return redirect('/delivery_list/')


def sparelist_ser(request):
    uid=request.session.get("uid")
    spr = Spare.objects.all()
    return render(request,"service/sparelist.html",{'spr':spr})


def addcart(request):
    id =request.GET.get("id")
    uid = request.session.get("uid")
    user = Services.objects.get(user=uid)
    product = Spare.objects.get(id=id)
   
    cart=CartItem.objects.create(user=user, product=product)
    return redirect('/sparelist_ser/',{'product':product})

def cartlist(request):
    uid = request.session.get("uid")
    service = Services.objects.get(user=uid)
    view = CartItem.objects.filter(user=service)
    viee = Spare.objects.all()
    total_amount = 0
    
    for item in view:
        item.total_amount = item.product.price * item.quantity
        total_amount += item.total_amount
    return render(request, "service/cart.html", {'view': view,'viee':viee,'total_amount':total_amount})

def deletecartid(request):
    id = request.GET.get('id')
    delete = CartItem.objects.filter(id=id).delete()
    print(delete)
    messages.info(request,"sucessfully Remove")
    return redirect('/cartlist')

def order(request):
    total_amount = request.GET.get('total_amount')
    uid = request.session.get("uid")
    user = Services.objects.get(user=uid)
    cart = CartItem.objects.filter(user=user)
    total = sum(i.product.price * i.quantity for i in cart)

    if request.POST:
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        postal_code = request.POST.get('postal_code')
        country = request.POST.get('country')

        order_ids = []  

        for item in cart:
            order = Order.objects.create(
                product=item.product,
                user=user,
                name=name,
                phone=phone,
                address=address,
                city=city,
                state=state,
                postal_code=postal_code,
                country=country
            )
            order_ids.append(order.id)

        cart.update(status="ordered")
        
        return redirect(f'/payment?order_id={order_ids[-1]}&total={total_amount}')

    return render(request, 'service/createorder.html', {'cart': cart, 'total_amount': total_amount})


def payment(request):
    order_id = request.GET.get('order_id') 
    total = request.GET.get('total')  
    print(total,"KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK")
    uid = request.session.get('uid') 

    if order_id:
        try:
            service_user = Services.objects.get(user=uid)
            order = Order.objects.get(id=order_id, user=service_user)
            if not total:
                total = sum(item.product.price * item.quantity for item in order.items.all())
            if not total or float(total) <= 0:
                return render(request, "user/payment.html", {'total': total})

            if request.method == 'POST':
                order.payment_status = 'paid'
                order.save()

                cart_items = CartItem.objects.filter(user=order.user)
                cart_items.delete() 
                messages.success(request, 'Payment successfully')
                return redirect('/orderdetails')

        except Order.DoesNotExist:
            messages.error(request, 'Order not found or invalid order ID')
            return redirect('/orderdetails')
    else:
        messages.error(request, 'Payment successfully')
        return redirect('/orderdetails')
    return render(request, "service/payment.html", {'total': total})

def orderdetails(request):
    uid = request.session["uid"]
    total = request.GET.get('total')
    user = Services.objects.get(user=uid)
    det  = Order.objects.filter(user=user)
    return render(request,"service/orderdetails.html",{'det':det,'total':total})


def vechile_buylistto(request):
    uid = request.session["uid"]
    list = Vehicle.objects.all()
    return render(request,"service/vch_detail.html",{'list':list})

# *********************************        CUSTOMER          **********************************#

def service_center(request):
    service = Services.objects.all()
    return render(request, "user/service_center.html", {'service': service})

def servicerequest(request):
    id=request.GET.get("id")
    uid = request.session["uid"]
    user = request.POST.get("id")
    user = Customer.objects.get(user=uid)
    SId = Services.objects.get(id=id)
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        car_model = request.POST.get("car_model")
        license_plate = request.POST.get("license_plate")
        service_date = request.POST.get("service_date")
        service_time = request.POST.get("service_time")
        description = request.POST.get("description")
        address = request.POST.get("address")

        ServiceRequest.objects.create(
            user=user,SId=SId,
            name=name,
            phone=phone,address=address,
            car_model=car_model,
            license_plate=license_plate,
            service_date=service_date,
            service_time=service_time,
            description=description)
        messages.success(request, "Service request created successfully!")
        return redirect("/requestdetails/")  

    return render(request, "user/requestform.html")

def requestdetails(request):
    uid = request.session["uid"]
    user = Customer.objects.get(user=uid)
    req = ServiceRequest.objects.filter(user=user)
    return render(request,"user/requestdetails.html",{'req':req})

def delete_data(request):
    id=request.GET.get('id')
    delete=ServiceRequest.objects.filter(id=id).delete()
    messages.info(request,"Deteted")
    return redirect('/requestdetails/')

def sell_vechile(request):
    uid = request.session.get("uid")
    print(uid)
    customer = Customer.objects.get(user=uid)
    service = Services.objects.filter(user=uid).first()   
    if request.POST:
        vehiclename = request.POST["vehiclename"]
        make_year = request.POST["make_year"]
        price = request.POST["price"]
        description = request.POST["description"]
        image = request.FILES['image']

        Vehicle.objects.create(
            customer=customer,
            vehiclename=vehiclename,
            make_year=make_year,
            price=price,
            description=description,
            image=image
        )
        messages.success(request, "Vehicle added for sale successfully!")
        return redirect('/userhome/')

    return render(request, 'user/sell_vehicle.html')

def vechile_list(request):
    uid = request.session.get('uid')
    customer = Customer.objects.get(user=uid)
    list = Vehicle.objects.filter(customer=customer)
    return render(request,"user/shop.html",{'list':list})


def userfeedback(request):
    id = request.GET.get("id")  
    uid = request.session["uid"]
    user = Customer.objects.get(id=uid)
    print(user,"............................................")   
    if request.POST:
        feedback = request.POST.get('feedback')
        abc = Feedback.objects.create(user=user,feedback=feedback)
        abc.save()
        return redirect('/userhome')
    return render(request,"user/userfeedback.html")

def vechile_buylist(request):
     uid = request.session.get('uid')
     lis = Vehicle.objects.filter(customer=uid)
     return render(request,"user/vechilelist.html",{'lis':lis})

def approve_vechile(request):
    id = request.GET.get("id")
    user = Vehicle.objects.filter(id=id).first()
    if user:
        user.status = "Approved"
        user.save() 
        messages.info(request,'Approved successfully')
    return redirect('/vechile_list/')

def vehicle_rejectq(request):
    id = request.GET.get("id")
    user = Vehicle.objects.filter(id=id).first()
    if user:
        user.status = "Rejected"
        user.save() 
        messages.info(request,'Rejected successfully')
    return redirect('/vechile_list/')




# +++++++++++++++++++++++++++++++++++++++++++ DELIVERY AGENT ++++++++++++++++++++++++++++++++++++++++++

def deliverypick(request):
    uid = request.session.get('uid')
    pice = ServiceRequest.objects.filter(user=uid)
    return render(request,"delivery/request.html",{'pice':pice})


def approvedel_request(request):
    id = request.GET.get("id")
    user = ServiceRequest.objects.filter(id=id).first()
    if user:
        user.status = "Delivered"
        user.save() 
        messages.info(request,'Delivery successfully')
    return redirect('/deliverypick/')

def approvedel(request):
    id = request.GET.get("id")
    user = ServiceRequest.objects.filter(id=id).first()
    if user:
        user.status = "Approved"
        user.save() 
        messages.info(request,'Approved successfully')
    return redirect('/deliverypick/')


def rejectdel_request(request):
    id = request.GET.get("id")
    user = ServiceRequest.objects.filter(id=id).first()
    if user:
        user.status = "rejected" 
        user.save() 
    messages.info(request,'User will Rejected Success')
    return redirect('/deliverypick/')


# ********************** Exporter ***********************************

def add_spare(request):
    uid = request.session.get("uid")
    eId = Exporter.objects.get(user=uid)
    if request.method == 'POST':
        name = request.POST.get('name')
        part_number = request.POST.get('part_number')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image = request.FILES.get('image')
 
        spare = Spare.objects.create(
            eId=eId,
            name=name,
            part_number=part_number,
            description=description,
            price=price,
            image=image
        )
        return redirect('/sparelist/')
    return render(request, 'exporter/addspare.html')

def sparelist(request):
    spr = Spare.objects.all()
    return render(request,"exporter/sparelist.html",{'spr':spr})

def exp_detail(request):
     uid = request.session.get('uid')
     ord = Order.objects.filter(product=uid)
     return render(request,"exporter/orderdetail.html",{'ord':ord})

def shipped(request):
    id = request.GET.get("id")
    order = Order.objects.filter(id=id).first()
    if order:
        order.status = "Shipped"
        order.save() 
        messages.info(request,'Shipped successfully')
    return redirect('/exp_detail')

def delivered(request):
    id = request.GET.get("id")
    order = Order.objects.filter(id=id).first()
    if order:
        order.status = "delivered"
        order.save() 
        messages.info(request,'delivered successfully')
    return redirect('/exp_detail')

def deletebb(request):
    id = request.GET.get('id')
    delete = Order.objects.filter(id=id).delete()
    messages.info(request,"sucessfully Remove")
    return redirect('/exp_detail')

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$


from datetime import date as date, datetime as dt
from django.db.models import Q, Min, Max

def chat(request):
    uid = request.session["uid"]
    sellerid = request.GET.get('id')  #
    print(sellerid,"%%%%%%")
    name = ""
    artistData = Customer.objects.all()
    id = request.GET.get("id")
    getChatData = Chat.objects.filter(
        Q(sellerid__user=uid) & Q(customerid=id))
    current_time = dt.now().time()
    formatted_time = current_time.strftime("%H:%M")
    user = Services.objects.get(user=uid)
    
    print(user,"**************")
    if id:
        customerid = Customer.objects.get(id=id)
        name = customerid.name 
    if request.POST:
        message = request.POST["message"]
        sendMsg = Chat.objects.create(
            sellerid=user, message=message, customerid=customerid, time=formatted_time, utype="service")
        sendMsg.save()
    return render(request, "service/reciever.html", {"artistData": artistData, "getChatData": getChatData, "customerid": name, "id": id})


def reply(request):
    uid = request.session["uid"]
    name = ""
    userData = Services.objects.all()
    id = request.GET.get("id")
    getChatData = Chat.objects.filter(
        Q(customerid__user=uid) & Q(sellerid=id))
    current_time = dt.now().time()
    formatted_time = current_time.strftime("%H:%M")
    customerid = Customer.objects.get(user=uid)
    if id:
        userid = Services.objects.get(id=id)
        name = userid.name 
    if request.POST:
        message = request.POST["message"]
        sendMsg = Chat.objects.create(
            sellerid=userid, message=message, customerid=customerid, time=formatted_time, utype="CUSTOMER")
        sendMsg.save()
    return render(request, "user/sender.html", {"userData": userData, "getChatData": getChatData, "userid": name, "id": id})


def billview(request):
    cus = Customer.objects.all()
    ser = ServiceRequest.objects.all()
    ord  = Order.objects.all()
    return render(request,"bill.html",{'cus':cus,'ser':ser,'ord':ord})

def invoice(request):
    cus = Customer.objects.all()
    ser = ServiceRequest.objects.all()
    ord = Order.objects.all()
    return render(request,"user/invoice.html",{'cus':cus,'ser':ser,'ord':ord})