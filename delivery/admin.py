from django.contrib import admin
from .models import DeliveryPartner, Restaurant, MenuItem, Order

admin.site.register(DeliveryPartner)
admin.site.register(Restaurant)
admin.site.register(MenuItem)
admin.site.register(Order)