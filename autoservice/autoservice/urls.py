"""
URL configuration for autoservice project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from app1 import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('userhome/', views.userhome),
    path('servicehome/', views.servicehome),
    path('deliveryhome/', views.deliveryhome),
    path('exporterhome/', views.exporterhome),
    path('login/', views.login),
    path('servicereg/', views.servicereg),
    path('customerreg/', views.customerreg),
    path('deliveryreg/', views.deliveryreg),
    path('exporterreg/', views.exporterreg),
    path('billview/', views.billview),
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^____________Servicer__________^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    # path('customer_approve/', views.customer_approve),
    # path('accept/', views.accept),
    # path('reject/', views.reject),
    path('approveservice_request/', views.approveservice_request),
    path('customer_rquest/', views.customer_rquest),
    path('ser_vechile_list/', views.ser_vechile_list),
    path('delivery_list/', views.delivery_list),
    path('acceptagent/', views.acceptagent),
    path('rejectagent/', views.rejectagent),
    path('completeser/', views.completeser),
    path('sparelist_ser/', views.sparelist_ser),
    path('addcart/', views.addcart),
    path('cartlist/', views.cartlist),
    path('deletecartid/', views.deletecartid),
    path('order/', views.order),
    path('payment/', views.payment),
    path('orderdetails/', views.orderdetails),
    path('vechile_buylistto/', views.vechile_buylistto),
    path('chat/', views.chat),
    # path('pay/', views.pay),

# ___________________________________________ CUSTOMER  __________________________________________
    path('service_center/', views.service_center),
    path('servicerequest/', views.servicerequest),
    path('requestdetails/', views.requestdetails),
    path('delete_data/', views.delete_data),
    path('sell_vechile/', views.sell_vechile),
    path('vechile_list/', views.vechile_list),
    path('userfeedback/', views.userfeedback),
    path('vechile_buylist/', views.vechile_buylist),
    path('approve_vechile/', views.approve_vechile),
    path('vehicle_rejectq/', views.vehicle_rejectq),
    path('reply/', views.reply),
    path('invoice/', views.invoice),

#++++++++++++++++++++++++++++++++++++ Delivery   +++++++++++++++++++++++++++++++++++++++++++++++++++++++
    path('deliverypick/', views.deliverypick),
    path('approvedel_request/', views.approvedel_request),
    path('rejectdel_request/', views.rejectdel_request),
    path('approvedel/', views.approvedel),

# __________________________________________ Expoter__________________________________________________________
    path('add_spare/', views.add_spare),
    path('sparelist/', views.sparelist),
    path('exp_detail/', views.exp_detail),
    path('shipped/', views.shipped),
    path('delivered/', views.delivered),
    path('deletebb/', views.deletebb),

]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)