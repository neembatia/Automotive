from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

class User(AbstractUser):
    """Extended user model with additional fields"""
    phone_number = models.CharField(
        max_length=15, 
        validators=[RegexValidator(r'^\+?1?\d{9,15}$')],
        blank=True,
        null=True
    )
    address = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        blank=True,
        null=True
    )
    
    # Dashboard access flags
    has_car_registered = models.BooleanField(default=False)
    
    def __str__(self):
        return self.username


class Car(models.Model):
    """Car model for registration and tracking"""
    CAR_SIZE_CHOICES = [
        ('SMALL', 'Small (1-4 passengers)'),
        ('MEDIUM', 'Medium (5-6 passengers)'),
        ('LARGE', 'Large (7+ passengers)'),
    ]
    
    CAR_CONDITION_CHOICES = [
        ('NEW', 'New'),
        ('USED', 'Used'),
        ('CERTIFIED', 'Certified Pre-Owned'),
    ]
    
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cars')
    
    # Required fields for all car registrations
    license_plate = models.CharField(max_length=20, unique=True)
    registration_number = models.CharField(max_length=50, unique=True)
    
    # Optional fields (required for selling/carpooling)
    make = models.CharField(max_length=100, blank=True, null=True)
    model = models.CharField(max_length=100, blank=True, null=True)
    year = models.IntegerField(blank=True, null=True)
    color = models.CharField(max_length=50, blank=True, null=True)
    size = models.CharField(
        max_length=10, 
        choices=CAR_SIZE_CHOICES,
        blank=True,
        null=True
    )
    condition = models.CharField(
        max_length=10,
        choices=CAR_CONDITION_CHOICES,
        blank=True,
        null=True
    )
    mileage = models.IntegerField(blank=True, null=True, help_text="In kilometers")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.make} {self.model} - {self.license_plate}" if self.make else f"Car {self.license_plate}"


class CarForSale(models.Model):
    """Cars listed for sale or lease"""
    SALE_TYPE_CHOICES = [
        ('SALE', 'For Sale'),
        ('LEASE', 'For Lease'),
    ]
    
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='sale_listings')
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cars_for_sale')
    
    sale_type = models.CharField(max_length=10, choices=SALE_TYPE_CHOICES, default='SALE')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField()
    
    # Images for the listing
    image1 = models.ImageField(upload_to='cars/sale/', blank=True, null=True)
    image2 = models.ImageField(upload_to='cars/sale/', blank=True, null=True)
    image3 = models.ImageField(upload_to='cars/sale/', blank=True, null=True)
    image4 = models.ImageField(upload_to='cars/sale/', blank=True, null=True)
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.car} - ${self.price} ({self.sale_type})"


class CarpoolListing(models.Model):
    """Carpool availability listings"""
    STATUS_CHOICES = [
        ('AVAILABLE', 'Available'),
        ('FULL', 'Full'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='carpool_listings')
    driver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='carpool_listings')
    
    # Driver photo (required for carpooling)
    driver_photo = models.ImageField(upload_to='drivers/')
    
    # Route and timing
    departure_location = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)
    departure_date = models.DateField()
    departure_time = models.TimeField()
    
    # Capacity
    total_seats = models.IntegerField()
    available_seats = models.IntegerField()
    
    # Pricing
    price_per_seat = models.DecimalField(max_digits=8, decimal_places=2)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='AVAILABLE')
    
    notes = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['departure_date', 'departure_time']
    
    def __str__(self):
        return f"{self.departure_location} to {self.destination} - {self.departure_date}"
    
    @property
    def booked_seats(self):
        return self.total_seats - self.available_seats


class CarpoolBooking(models.Model):
    """Track carpool bookings"""
    BOOKING_STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
        ('COMPLETED', 'Completed'),
    ]
    
    carpool = models.ForeignKey(CarpoolListing, on_delete=models.CASCADE, related_name='bookings')
    passenger = models.ForeignKey(User, on_delete=models.CASCADE, related_name='carpool_bookings')
    
    seats_booked = models.IntegerField(default=1)
    status = models.CharField(max_length=20, choices=BOOKING_STATUS_CHOICES, default='PENDING')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.passenger.username} - {self.carpool} ({self.seats_booked} seats)"


class InsuranceProvider(models.Model):
    """Store insurance provider information and API endpoints"""
    name = models.CharField(max_length=200)
    api_endpoint = models.URLField()
    logo = models.ImageField(upload_to='insurance/', blank=True, null=True)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name


class AutoPart(models.Model):
    """Auto parts for sale"""
    CONDITION_CHOICES = [
        ('NEW', 'New'),
        ('USED_EXCELLENT', 'Used - Excellent'),
        ('USED_GOOD', 'Used - Good'),
        ('USED_FAIR', 'Used - Fair'),
        ('REFURBISHED', 'Refurbished'),
    ]
    
    CATEGORY_CHOICES = [
        ('ENGINE', 'Engine & Transmission'),
        ('BRAKES', 'Brakes & Suspension'),
        ('ELECTRICAL', 'Electrical & Lighting'),
        ('BODY', 'Body & Exterior'),
        ('INTERIOR', 'Interior & Accessories'),
        ('WHEELS', 'Wheels & Tires'),
        ('EXHAUST', 'Exhaust & Emissions'),
        ('COOLING', 'Cooling & Heating'),
        ('FILTERS', 'Filters & Fluids'),
        ('OTHER', 'Other Parts'),
    ]
    
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='auto_parts_for_sale')
    
    # Part information
    name = models.CharField(max_length=200, help_text="e.g., Front Brake Pads for Toyota Corolla")
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    
    # Compatibility (optional)
    compatible_make = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., Toyota")
    compatible_model = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., Corolla")
    compatible_year = models.CharField(max_length=50, blank=True, null=True, help_text="e.g., 2015-2020")
    
    # Pricing
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Images (up to 5 photos)
    image1 = models.ImageField(upload_to='auto_parts/', blank=True, null=True)
    image2 = models.ImageField(upload_to='auto_parts/', blank=True, null=True)
    image3 = models.ImageField(upload_to='auto_parts/', blank=True, null=True)
    image4 = models.ImageField(upload_to='auto_parts/', blank=True, null=True)
    image5 = models.ImageField(upload_to='auto_parts/', blank=True, null=True)
    
    # Availability
    quantity = models.IntegerField(default=1, help_text="Number of units available")
    is_active = models.BooleanField(default=True)
    
    # Contact information
    contact_phone = models.CharField(max_length=15, blank=True, null=True)
    contact_email = models.EmailField(blank=True, null=True)
    location = models.CharField(max_length=200, blank=True, null=True, help_text="City or area")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Auto Part'
        verbose_name_plural = 'Auto Parts'
    
    def __str__(self):
        return f"{self.name} - ${self.price}"
    
    def get_all_images(self):
        """Return list of all non-null images"""
        images = []
        for i in range(1, 6):
            img = getattr(self, f'image{i}')
            if img:
                images.append(img)
        return images