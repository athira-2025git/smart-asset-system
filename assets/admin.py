
from django.contrib import admin
from .models import User, Asset, InventoryItem, Assignment, RepairTicket


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role')
    search_fields = ('username', 'email')
    list_filter = ('role',)


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('name', 'asset_type', 'serial_number', 'status')
    search_fields = ('name', 'serial_number')
    list_filter = ('status', 'asset_type')
    ordering = ('name',)


@admin.register(InventoryItem)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ('item_type', 'quantity', 'threshold')
    search_fields = ('item_type',)


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('asset', 'employee', 'date_assigned', 'date_returned')
    list_filter = ('date_assigned',)


@admin.register(RepairTicket)
class RepairTicketAdmin(admin.ModelAdmin):
    list_display = ('asset', 'status', 'assigned_technician')
    list_filter = ('status',)
    search_fields = ('assigned_technician',)