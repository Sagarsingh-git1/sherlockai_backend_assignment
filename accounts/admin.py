from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin
# Register your models here.

class CustomUserAdmin(UserAdmin):
    list_display=['id','username','email','first_name','last_name','phone','is_active']

    search_fields=['id','username','email','first_name','last_name']

    list_display_links=('id','username','email')

   
admin.site.register(User,CustomUserAdmin)

