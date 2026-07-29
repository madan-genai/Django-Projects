from django.contrib import admin

# Register your models here.
from .models import *

class HomeAdmin(admin.ModelAdmin):
    list_display=[
        "hotel_name","hotel_price","hotel_description"
    ]

admin.site.register(Hotel,HomeAdmin)