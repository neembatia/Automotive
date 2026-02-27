from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Car, CarForSale, CarpoolListing, CarpoolBooking, InsuranceProvider, AutoPart


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Custom user admin"""
    list_display = ['username', 'email', 'first_name', 'last_name', 'has_car_registered', 'is_staff']
    list_filter = ['has_car_registered', 'is_staff', 'is_superuser']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': ('phone_number', 'address', 'date_of_birth', 'profile_picture', 'has_car_registered')
        }),
    )


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    """Car admin"""
    list_display = ['license_plate', 'make', 'model', 'year', 'owner', 'created_at']
    list_filter = ['size', 'condition', 'created_at']
    search_fields = ['license_plate', 'registration_number', 'make', 'model', 'owner__username']
    date_hierarchy = 'created_at'


@admin.register(CarForSale)
class CarForSaleAdmin(admin.ModelAdmin):
    """Car for sale admin"""
    list_display = ['car', 'seller', 'sale_type', 'price', 'is_active', 'created_at']
    list_filter = ['sale_type', 'is_active', 'created_at']
    search_fields = ['car__make', 'car__model', 'seller__username']
    date_hierarchy = 'created_at'


@admin.register(CarpoolListing)
class CarpoolListingAdmin(admin.ModelAdmin):
    """Carpool listing admin"""
    list_display = ['departure_location', 'destination', 'departure_date', 'driver', 'status', 'available_seats']
    list_filter = ['status', 'departure_date', 'created_at']
    search_fields = ['departure_location', 'destination', 'driver__username']
    date_hierarchy = 'departure_date'


@admin.register(CarpoolBooking)
class CarpoolBookingAdmin(admin.ModelAdmin):
    """Carpool booking admin"""
    list_display = ['passenger', 'carpool', 'seats_booked', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['passenger__username', 'carpool__departure_location', 'carpool__destination']
    date_hierarchy = 'created_at'


@admin.register(InsuranceProvider)
class InsuranceProviderAdmin(admin.ModelAdmin):
    """Insurance provider admin"""
    list_display = ['name', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']


@admin.register(AutoPart)
class AutoPartAdmin(admin.ModelAdmin):
    list_display = ['name', 'seller', 'category', 'condition', 'price', 'quantity', 'is_active', 'created_at']
    list_filter = ['category', 'condition', 'is_active', 'created_at']
    search_fields = ['name', 'description', 'compatible_make', 'compatible_model', 'seller__username']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'updated_at']