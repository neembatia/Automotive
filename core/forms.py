from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Car, CarForSale, CarpoolListing

class UserRegistrationForm(UserCreationForm):
    """Form for initial user registration"""
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=15, required=False)
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)
    date_of_birth = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'first_name', 
                  'last_name', 'phone_number', 'address', 'date_of_birth']


class CarRegistrationForm(forms.ModelForm):
    """Form for basic car registration (required fields only)"""
    class Meta:
        model = Car
        fields = ['license_plate', 'registration_number']
        widgets = {
            'license_plate': forms.TextInput(attrs={'class': 'form-control'}),
            'registration_number': forms.TextInput(attrs={'class': 'form-control'}),
        }


class CarDetailForm(forms.ModelForm):
    """Form for adding complete car details"""
    class Meta:
        model = Car
        fields = ['license_plate', 'registration_number', 'make', 'model', 
                  'year', 'color', 'size', 'condition', 'mileage']
        widgets = {
            'license_plate': forms.TextInput(attrs={'class': 'form-control'}),
            'registration_number': forms.TextInput(attrs={'class': 'form-control'}),
            'make': forms.TextInput(attrs={'class': 'form-control'}),
            'model': forms.TextInput(attrs={'class': 'form-control'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'min': 1900, 'max': 2030}),
            'color': forms.TextInput(attrs={'class': 'form-control'}),
            'size': forms.Select(attrs={'class': 'form-control'}),
            'condition': forms.Select(attrs={'class': 'form-control'}),
            'mileage': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class CarForSaleForm(forms.ModelForm):
    """Form for listing a car for sale or lease"""
    class Meta:
        model = CarForSale
        fields = ['car', 'sale_type', 'price', 'description', 
                  'image1', 'image2', 'image3', 'image4']
        widgets = {
            'car': forms.Select(attrs={'class': 'form-control'}),
            'sale_type': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
    
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            # Only show cars owned by the current user
            self.fields['car'].queryset = Car.objects.filter(owner=user)


class CarpoolListingForm(forms.ModelForm):
    """Form for creating carpool listings"""
    class Meta:
        model = CarpoolListing
        fields = ['car', 'driver_photo', 'departure_location', 'destination', 
                  'departure_date', 'departure_time', 'total_seats', 
                  'available_seats', 'price_per_seat', 'notes']
        widgets = {
            'car': forms.Select(attrs={'class': 'form-control'}),
            'departure_location': forms.TextInput(attrs={'class': 'form-control'}),
            'destination': forms.TextInput(attrs={'class': 'form-control'}),
            'departure_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'departure_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'total_seats': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'available_seats': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'price_per_seat': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
    
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            # Only show cars owned by the current user
            self.fields['car'].queryset = Car.objects.filter(owner=user)


class CarFilterForm(forms.Form):
    """Form for filtering cars for sale"""
    make = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Make'}))
    model = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Model'}))
    min_price = forms.DecimalField(required=False, widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Min Price'}))
    max_price = forms.DecimalField(required=False, widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Max Price'}))
    condition = forms.ChoiceField(
        choices=[('', 'All Conditions')] + list(Car.CAR_CONDITION_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    sale_type = forms.ChoiceField(
        choices=[('', 'All Types')] + list(CarForSale.SALE_TYPE_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )


class CarpoolFilterForm(forms.Form):
    """Form for filtering carpool listings"""
    departure_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'placeholder': 'Date'})
    )
    car_size = forms.ChoiceField(
        choices=[('', 'All Sizes')] + list(Car.CAR_SIZE_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    min_seats = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Min Seats Available'})
    )
    departure_location = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'From'})
    )
    destination = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'To'})
    )


class UserProfileForm(forms.ModelForm):
    """Form for editing user profile"""
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'phone_number', 
                  'address', 'date_of_birth', 'profile_picture']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+254712345678'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        help_texts = {
            'phone_number': 'Include country code (e.g., +254712345678)',
        }


class ChangePasswordForm(forms.Form):
    """Form for changing password"""
    old_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        label='Current Password'
    )
    new_password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        label='New Password',
        help_text='Password must be at least 8 characters and not entirely numeric.'
    )
    new_password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        label='Confirm New Password'
    )
    
    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)
    
    def clean_old_password(self):
        old_password = self.cleaned_data.get('old_password')
        if not self.user.check_password(old_password):
            raise forms.ValidationError('Your current password is incorrect.')
        return old_password
    
    def clean(self):
        cleaned_data = super().clean()
        new_password1 = cleaned_data.get('new_password1')
        new_password2 = cleaned_data.get('new_password2')
        
        if new_password1 and new_password2:
            if new_password1 != new_password2:
                raise forms.ValidationError('The two password fields must match.')
        
        return cleaned_data


from .models import AutoPart

class AutoPartForm(forms.ModelForm):
    """Form for listing auto parts for sale"""
    class Meta:
        model = AutoPart
        fields = ['name', 'description', 'category', 'condition', 
                  'compatible_make', 'compatible_model', 'compatible_year',
                  'price', 'quantity', 'location', 'contact_phone', 'contact_email',
                  'image1', 'image2', 'image3', 'image4', 'image5']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Front Brake Pads for Toyota Corolla'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe the part condition, specifications, etc.'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'condition': forms.Select(attrs={'class': 'form-control'}),
            'compatible_make': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Toyota'}),
            'compatible_model': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Corolla, Camry'}),
            'compatible_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 2015-2020'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City or area'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+254712345678'}),
            'contact_email': forms.EmailInput(attrs={'class': 'form-control'}),
        }


class AutoPartFilterForm(forms.Form):
    """Form for filtering auto parts"""
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search parts...'})
    )
    category = forms.ChoiceField(
        choices=[('', 'All Categories')] + list(AutoPart.CATEGORY_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    condition = forms.ChoiceField(
        choices=[('', 'All Conditions')] + list(AutoPart.CONDITION_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    make = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Make'})
    )
    model = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Model'})
    )
    min_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Min Price'})
    )
    max_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Max Price'})
    )        