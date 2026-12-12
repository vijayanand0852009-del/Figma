from django.contrib import admin
from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('name', 'reg_no', 'mobile_no', 'age', 'dept', 'event', 'created_at')
    search_fields = ('name', 'reg_no', 'dept', 'event')
    list_filter = ('event', 'dept')
