from django.urls import path
from . import views
from two_factor.views import (
    SetupView, SetupCompleteView, BackupTokensView, 
    DisableView, ProfileView
)

urlpatterns = [
    # Home and authentication
    path('', views.home, name='home'),
    # path('register/', views.register, name='register'),
    # path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Customer dashboard (default for all users)
    path('dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('car-sales/', views.car_sales_view, name='car_sales'),
    path('carpool/', views.carpool_view, name='carpool_view'),
    path('insurance/', views.insurance_view, name='insurance'),
    
    # Carpool dashboard (requires car registration)
    path('carpool-dashboard/', views.carpool_dashboard, name='carpool_dashboard'),
    path('carpool/create/', views.create_carpool_listing, name='create_carpool_listing'),
    path('carpool/delete/<int:listing_id>/', views.delete_carpool_listing, name='delete_carpool_listing'),
    
    # Seller dashboard (requires car registration)
    path('seller-dashboard/', views.seller_dashboard, name='seller_dashboard'),
    path('sell/create/', views.create_car_sale_listing, name='create_car_sale_listing'),
    path('sell/delete/<int:listing_id>/', views.delete_sale_listing, name='delete_sale_listing'),
    
    # Settings and car management
    path('settings/', views.settings, name='settings'),
    path('car/delete/<int:car_id>/', views.delete_car, name='delete_car'),
    path('car/edit/<int:car_id>/', views.edit_car, name='edit_car'),

    #profile
    path('profile/', views.profile, name='profile'),
    path('profile/change-password/', views.change_password, name='change_password'),
    path('profile/delete-picture/', views.delete_profile_picture, name='delete_profile_picture'),
    
    #2FA
    path('account/two-factor/setup/', SetupView.as_view(), name='two_factor_setup'),
    path('account/two-factor/setup/complete/', SetupCompleteView.as_view(), name='two_factor_setup_complete'),
    path('account/two-factor/backup/tokens/', BackupTokensView.as_view(), name='two_factor_backup_tokens'),
    path('account/two-factor/', ProfileView.as_view(), name='two_factor_profile'),
    path('account/two-factor/disable/', DisableView.as_view(), name='two_factor_disable'),

    #auto parts
    path('auto-parts/', views.auto_parts_marketplace, name='auto_parts_marketplace'),
    path('auto-parts/<int:part_id>/', views.auto_part_detail, name='auto_part_detail'),
    path('auto-parts/create/', views.create_auto_part_listing, name='create_auto_part_listing'),
    path('auto-parts/my-listings/', views.my_auto_parts, name='my_auto_parts'),
    path('auto-parts/edit/<int:part_id>/', views.edit_auto_part, name='edit_auto_part'),
    path('auto-parts/delete/<int:part_id>/', views.delete_auto_part, name='delete_auto_part'),
    path('auto-parts/toggle/<int:part_id>/', views.toggle_auto_part_status, name='toggle_auto_part_status'),
]
