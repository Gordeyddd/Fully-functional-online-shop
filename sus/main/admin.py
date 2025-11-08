from django.contrib import admin
from main.models import *
from cart.models import *

admin.site.register(Product)
admin.site.register(Category)
admin.site.register(Features)
admin.site.register(Harakteristiki)
admin.site.register(HarValue)
admin.site.register(Cart)
admin.site.register(Cartitems)