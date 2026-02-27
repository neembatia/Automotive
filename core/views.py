from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import User, Car, CarForSale, CarpoolListing, CarpoolBooking, InsuranceProvider
from .forms import (UserRegistrationForm, CarRegistrationForm, CarDetailForm,
                   CarForSaleForm, CarpoolListingForm, CarFilterForm, CarpoolFilterForm)
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .forms import (UserRegistrationForm, CarRegistrationForm, CarDetailForm,
                   CarForSaleForm, CarpoolListingForm, CarFilterForm, CarpoolFilterForm,
                   UserProfileForm, ChangePasswordForm)
from .models import AutoPart
from .forms import AutoPartForm, AutoPartFilterForm                   

def home(request):
    """Landing page"""
    return render(request, 'home.html')


def register(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Automotive Platform.')
            return redirect('customer_dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})


def user_login(request):
    """User login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('customer_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'registration/login.html')


def user_logout(request):
    """User logout view"""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


@login_required
def customer_dashboard(request):
    """Customer dashboard - available to all registered users"""
    context = {
        'user': request.user,
        'has_car': request.user.has_car_registered,
    }
    return render(request, 'dashboards/customer_dashboard.html', context)


@login_required
def car_sales_view(request):
    """View all cars for sale with filtering"""
    cars_for_sale = CarForSale.objects.filter(is_active=True).select_related('car', 'seller')
    
    # Apply filters
    filter_form = CarFilterForm(request.GET)
    if filter_form.is_valid():
        if filter_form.cleaned_data.get('make'):
            cars_for_sale = cars_for_sale.filter(
                car__make__icontains=filter_form.cleaned_data['make']
            )
        if filter_form.cleaned_data.get('model'):
            cars_for_sale = cars_for_sale.filter(
                car__model__icontains=filter_form.cleaned_data['model']
            )
        if filter_form.cleaned_data.get('min_price'):
            cars_for_sale = cars_for_sale.filter(
                price__gte=filter_form.cleaned_data['min_price']
            )
        if filter_form.cleaned_data.get('max_price'):
            cars_for_sale = cars_for_sale.filter(
                price__lte=filter_form.cleaned_data['max_price']
            )
        if filter_form.cleaned_data.get('condition'):
            cars_for_sale = cars_for_sale.filter(
                car__condition=filter_form.cleaned_data['condition']
            )
        if filter_form.cleaned_data.get('sale_type'):
            cars_for_sale = cars_for_sale.filter(
                sale_type=filter_form.cleaned_data['sale_type']
            )
    
    context = {
        'cars_for_sale': cars_for_sale,
        'filter_form': filter_form,
    }
    return render(request, 'car_sales.html', context)


@login_required
def carpool_view(request):
    """View all carpool listings with filtering"""
    carpool_listings = CarpoolListing.objects.filter(
        status='AVAILABLE'
    ).select_related('car', 'driver')
    
    # Apply filters
    filter_form = CarpoolFilterForm(request.GET)
    if filter_form.is_valid():
        if filter_form.cleaned_data.get('departure_date'):
            carpool_listings = carpool_listings.filter(
                departure_date=filter_form.cleaned_data['departure_date']
            )
        if filter_form.cleaned_data.get('car_size'):
            carpool_listings = carpool_listings.filter(
                car__size=filter_form.cleaned_data['car_size']
            )
        if filter_form.cleaned_data.get('min_seats'):
            carpool_listings = carpool_listings.filter(
                available_seats__gte=filter_form.cleaned_data['min_seats']
            )
        if filter_form.cleaned_data.get('departure_location'):
            carpool_listings = carpool_listings.filter(
                departure_location__icontains=filter_form.cleaned_data['departure_location']
            )
        if filter_form.cleaned_data.get('destination'):
            carpool_listings = carpool_listings.filter(
                destination__icontains=filter_form.cleaned_data['destination']
            )
    
    context = {
        'carpool_listings': carpool_listings,
        'filter_form': filter_form,
    }
    return render(request, 'carpool_view.html', context)


@login_required
def insurance_view(request):
    """View insurance providers and their API endpoints"""
    providers = InsuranceProvider.objects.filter(is_active=True)
    context = {
        'providers': providers,
    }
    return render(request, 'insurance.html', context)


@login_required
def carpool_dashboard(request):
    """Dashboard for car owners to manage carpooling"""
    if not request.user.has_car_registered:
        messages.warning(request, 'Please register a car first to access the carpool dashboard.')
        return redirect('settings')
    
    # Get user's carpool listings
    user_listings = CarpoolListing.objects.filter(
        driver=request.user
    ).select_related('car')
    
    context = {
        'user_listings': user_listings,
    }
    return render(request, 'dashboards/carpool_dashboard.html', context)


@login_required
def create_carpool_listing(request):
    """Create a new carpool listing"""
    if not request.user.has_car_registered:
        messages.warning(request, 'Please register a car first.')
        return redirect('settings')
    
    if request.method == 'POST':
        form = CarpoolListingForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.driver = request.user
            listing.save()
            messages.success(request, 'Carpool listing created successfully!')
            return redirect('carpool_dashboard')
    else:
        form = CarpoolListingForm(user=request.user)
    
    return render(request, 'create_carpool_listing.html', {'form': form})


@login_required
def seller_dashboard(request):
    """Dashboard for car sellers"""
    if not request.user.has_car_registered:
        messages.warning(request, 'Please register a car first to access the seller dashboard.')
        return redirect('settings')
    
    # Get user's cars for sale
    user_listings = CarForSale.objects.filter(
        seller=request.user
    ).select_related('car')
    
    context = {
        'user_listings': user_listings,
    }
    return render(request, 'dashboards/seller_dashboard.html', context)


@login_required
def create_car_sale_listing(request):
    """Create a new car sale listing"""
    if not request.user.has_car_registered:
        messages.warning(request, 'Please register a car first.')
        return redirect('settings')
    
    if request.method == 'POST':
        form = CarForSaleForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.seller = request.user
            listing.save()
            messages.success(request, 'Car listing created successfully!')
            return redirect('seller_dashboard')
    else:
        form = CarForSaleForm(user=request.user)
    
    return render(request, 'create_car_sale_listing.html', {'form': form})


@login_required
def settings(request):
    """User settings page for managing cars and profile"""
    user_cars = Car.objects.filter(owner=request.user)
    
    if request.method == 'POST':
        if 'add_car' in request.POST:
            car_form = CarDetailForm(request.POST)
            if car_form.is_valid():
                car = car_form.save(commit=False)
                car.owner = request.user
                car.save()
                # Update user flag
                request.user.has_car_registered = True
                request.user.save()
                messages.success(request, 'Car added successfully!')
                return redirect('settings')
        else:
            car_form = CarDetailForm()
    else:
        car_form = CarDetailForm()
    
    context = {
        'user_cars': user_cars,
        'car_form': car_form,
    }
    return render(request, 'settings.html', context)


@login_required
def delete_car(request, car_id):
    """Delete a user's car"""
    car = get_object_or_404(Car, id=car_id, owner=request.user)
    car.delete()
    
    # Check if user still has cars
    if not Car.objects.filter(owner=request.user).exists():
        request.user.has_car_registered = False
        request.user.save()
    
    messages.success(request, 'Car deleted successfully!')
    return redirect('settings')


@login_required
def edit_car(request, car_id):
    """Edit a user's car details"""
    car = get_object_or_404(Car, id=car_id, owner=request.user)
    
    if request.method == 'POST':
        form = CarDetailForm(request.POST, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, 'Car updated successfully!')
            return redirect('settings')
    else:
        form = CarDetailForm(instance=car)
    
    return render(request, 'edit_car.html', {'form': form, 'car': car})


@login_required
def delete_sale_listing(request, listing_id):
    """Delete a car sale listing"""
    listing = get_object_or_404(CarForSale, id=listing_id, seller=request.user)
    listing.delete()
    messages.success(request, 'Listing deleted successfully!')
    return redirect('seller_dashboard')


@login_required
def delete_carpool_listing(request, listing_id):
    """Delete a carpool listing"""
    listing = get_object_or_404(CarpoolListing, id=listing_id, driver=request.user)
    listing.delete()
    messages.success(request, 'Carpool listing deleted successfully!')
    return redirect('carpool_dashboard')



@login_required
def profile(request):
    """User profile view and edit"""
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)
    
    context = {
        'form': form,
        'user': request.user,
    }
    return render(request, 'profile.html', context)


@login_required
def change_password(request):
    """Change user password"""
    if request.method == 'POST':
        form = ChangePasswordForm(request.user, request.POST)
        if form.is_valid():
            new_password = form.cleaned_data['new_password1']
            
            # Validate the new password
            try:
                validate_password(new_password, request.user)
            except ValidationError as e:
                for error in e.messages:
                    form.add_error('new_password1', error)
            else:
                # Set the new password
                request.user.set_password(new_password)
                request.user.save()
                
                # Keep the user logged in after password change
                update_session_auth_hash(request, request.user)
                
                messages.success(request, 'Your password has been changed successfully!')
                return redirect('profile')
    else:
        form = ChangePasswordForm(request.user)
    
    return render(request, 'change_password.html', {'form': form})


@login_required
def delete_profile_picture(request):
    """Delete user's profile picture"""
    if request.user.profile_picture:
        request.user.profile_picture.delete()
        request.user.save()
        messages.success(request, 'Profile picture deleted successfully!')
    return redirect('profile')
    

@login_required
def auto_parts_marketplace(request):
    """View all auto parts for sale with filtering"""
    parts = AutoPart.objects.filter(is_active=True).select_related('seller')
    
    # Apply filters
    filter_form = AutoPartFilterForm(request.GET)
    if filter_form.is_valid():
        if filter_form.cleaned_data.get('search'):
            search = filter_form.cleaned_data['search']
            parts = parts.filter(
                Q(name__icontains=search) |
                Q(description__icontains=search) |
                Q(compatible_make__icontains=search) |
                Q(compatible_model__icontains=search)
            )
        
        if filter_form.cleaned_data.get('category'):
            parts = parts.filter(category=filter_form.cleaned_data['category'])
        
        if filter_form.cleaned_data.get('condition'):
            parts = parts.filter(condition=filter_form.cleaned_data['condition'])
        
        if filter_form.cleaned_data.get('make'):
            parts = parts.filter(compatible_make__icontains=filter_form.cleaned_data['make'])
        
        if filter_form.cleaned_data.get('model'):
            parts = parts.filter(compatible_model__icontains=filter_form.cleaned_data['model'])
        
        if filter_form.cleaned_data.get('min_price'):
            parts = parts.filter(price__gte=filter_form.cleaned_data['min_price'])
        
        if filter_form.cleaned_data.get('max_price'):
            parts = parts.filter(price__lte=filter_form.cleaned_data['max_price'])
    
    context = {
        'parts': parts,
        'filter_form': filter_form,
    }
    return render(request, 'auto_parts_marketplace.html', context)


@login_required
def auto_part_detail(request, part_id):
    """View detailed information about a specific auto part"""
    part = get_object_or_404(AutoPart, id=part_id)
    
    # Get other parts from the same seller
    other_parts = AutoPart.objects.filter(
        seller=part.seller, 
        is_active=True
    ).exclude(id=part_id)[:4]
    
    context = {
        'part': part,
        'other_parts': other_parts,
    }
    return render(request, 'auto_part_detail.html', context)


@login_required
def create_auto_part_listing(request):
    """Create a new auto part listing"""
    if request.method == 'POST':
        form = AutoPartForm(request.POST, request.FILES)
        if form.is_valid():
            part = form.save(commit=False)
            part.seller = request.user
            
            # Auto-fill contact info if not provided
            if not part.contact_email:
                part.contact_email = request.user.email
            if not part.contact_phone and request.user.phone_number:
                part.contact_phone = request.user.phone_number
            
            part.save()
            messages.success(request, 'Auto part listing created successfully!')
            return redirect('my_auto_parts')
    else:
        # Pre-fill contact info
        initial_data = {
            'contact_email': request.user.email,
            'contact_phone': request.user.phone_number,
        }
        form = AutoPartForm(initial=initial_data)
    
    return render(request, 'create_auto_part_listing.html', {'form': form})


@login_required
def my_auto_parts(request):
    """View user's own auto parts listings"""
    user_parts = AutoPart.objects.filter(seller=request.user).order_by('-created_at')
    
    context = {
        'user_parts': user_parts,
    }
    return render(request, 'my_auto_parts.html', context)


@login_required
def edit_auto_part(request, part_id):
    """Edit an auto part listing"""
    part = get_object_or_404(AutoPart, id=part_id, seller=request.user)
    
    if request.method == 'POST':
        form = AutoPartForm(request.POST, request.FILES, instance=part)
        if form.is_valid():
            form.save()
            messages.success(request, 'Auto part listing updated successfully!')
            return redirect('my_auto_parts')
    else:
        form = AutoPartForm(instance=part)
    
    return render(request, 'edit_auto_part.html', {'form': form, 'part': part})


@login_required
def delete_auto_part(request, part_id):
    """Delete an auto part listing"""
    part = get_object_or_404(AutoPart, id=part_id, seller=request.user)
    part.delete()
    messages.success(request, 'Auto part listing deleted successfully!')
    return redirect('my_auto_parts')


@login_required
def toggle_auto_part_status(request, part_id):
    """Toggle auto part listing active/inactive status"""
    part = get_object_or_404(AutoPart, id=part_id, seller=request.user)
    part.is_active = not part.is_active
    part.save()
    
    status = "activated" if part.is_active else "deactivated"
    messages.success(request, f'Auto part listing {status} successfully!')
    return redirect('my_auto_parts')
