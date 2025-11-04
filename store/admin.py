from django.contrib import admin
from .models import Product, Customer, Order, OrderItem, Address, Cart, CartItem, Promation


admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Promation)


class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'inventory', 'collection')
    search_fields = ('title', 'description')
    list_filter = ('collection',)
    ordering = ('-last_updated',)
admin.site.register(Product, ProductAdmin)

class CustomerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'membership')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('membership',)
    ordering = ('last_name',)
admin.site.register(Customer, CustomerAdmin)

class orderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'placed_at', 'payment_status')
    search_fields = ('customer__first_name', 'customer__last_name', 'id')
    list_filter = ('payment_status',)
    ordering = ('-placed_at',)
admin.site.register(Order, orderAdmin)

class orderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'unit_price')
    search_fields = ('order__id', 'product__title')
    ordering = ('order__placed_at',)
admin.site.register(OrderItem, orderItemAdmin)

class AddressAdmin(admin.ModelAdmin):
    list_display = ('customer', 'street', 'city', 'zip_code')
    search_fields = ('customer__first_name', 'customer__last_name', 'street', 'city', 'zip_code')
    ordering = ('customer__last_name',)
admin.site.register(Address, AddressAdmin)

