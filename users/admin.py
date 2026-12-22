from django.contrib import admin
from .models import CustomUser, ConfirmCode

admin.site.register(CustomUser)
admin.site.register(ConfirmCode)

