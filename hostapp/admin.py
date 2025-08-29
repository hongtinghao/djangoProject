from django.contrib import admin
from .models import City, DataCenter, Host, HostStat

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'created_at')
    search_fields = ('name', 'code')

@admin.register(DataCenter)
class DataCenterAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'city', 'created_at')
    list_filter = ('city',)
    search_fields = ('name', 'code')

@admin.register(Host)
class HostAdmin(admin.ModelAdmin):
    list_display = ('hostname', 'ip_address', 'status', 'city', 'data_center', 'last_password_change')
    list_filter = ('status', 'city', 'data_center')
    search_fields = ('hostname', 'ip_address')

@admin.register(HostStat)
class HostStatAdmin(admin.ModelAdmin):
    list_display = ('date', 'city', 'data_center', 'host_count')
    list_filter = ('date', 'city', 'data_center')