# 🚀 Quick Start Guide - Automotive Platform

## Get Started in 5 Minutes!

### Step 1: Install Dependencies

```bash
cd automotive_platform
pip install -r requirements.txt
```

**Required packages:**
- Django 4.2+
- Pillow (for image handling)
- firebase-admin (for future Firebase integration)
- python-decouple (for environment variables)

### Step 2: Initialize Database

```bash
python manage.py makemigrations
python manage.py migrate
```

This creates the SQLite database with all necessary tables.

### Step 3: Create Admin Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### Step 4: Run the Server

```bash
python manage.py runserver
```

Visit **http://localhost:8000** in your browser!

## 🎯 First Steps After Setup

### 1. Register a User Account
- Go to http://localhost:8000
- Click "Register"
- Fill in the registration form
- You'll be automatically logged in

### 2. Access Customer Dashboard
After registration, you'll see the Customer Dashboard with access to:
- Browse Cars for Sale
- Find Carpool Rides
- View Insurance Options

### 3. Register Your Car (Unlock More Features)
- Click "Settings" in the navigation
- Fill in the "Add New Car" form
- **Minimum required**: License Plate + Registration Number
- **Optional**: Make, Model, Year, Color, Size, Condition, Mileage

Once you register a car, you unlock:
- **Carpool Dashboard**: Offer rides to others
- **Seller Dashboard**: List cars for sale or lease

### 4. Create Your First Listing

#### To Create a Carpool Listing:
1. Go to "My Carpools" in navigation
2. Click "Create New Listing"
3. Fill in:
   - Select your car
   - Upload driver photo
   - Set route (from/to)
   - Choose date and time
   - Set available seats and price per seat
4. Submit!

#### To Sell a Car:
1. Go to "My Listings" in navigation
2. Click "Create New Listing"
3. Fill in:
   - Select your car
   - Choose Sale or Lease
   - Set price
   - Write description
   - Upload car photos (at least 1 required)
4. Submit!

## 🔧 Admin Panel

Access the admin panel at **http://localhost:8000/admin**

Login with the superuser account you created.

From here you can:
- Manage all users
- View and edit all cars
- Moderate listings
- Add insurance providers
- View bookings

## 📁 Project Structure

```
automotive_platform/
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── README.md                    # Full documentation
├── FIREBASE_SETUP.md           # Firebase integration guide
├── setup.sh                     # Quick setup script
├── automotive_platform/         # Project settings
│   ├── settings.py             # Configuration
│   └── urls.py                 # Main URL routing
├── core/                        # Main application
│   ├── models.py               # Database models
│   ├── views.py                # View logic
│   ├── forms.py                # Form definitions
│   ├── urls.py                 # App URLs
│   └── admin.py                # Admin configuration
├── templates/                   # HTML templates
│   ├── base.html               # Base template
│   ├── home.html               # Landing page
│   ├── registration/           # Login/Register
│   ├── dashboards/             # All dashboards
│   ├── car_sales.html          # Car marketplace
│   ├── carpool_view.html       # Carpool listings
│   └── settings.html           # User settings
├── static/                      # CSS, JS, images
└── media/                       # User uploads
    ├── cars/                    # Car photos
    └── drivers/                 # Driver photos
```

## 🎨 Key Features Summary

### Customer Dashboard ✅
- **View Cars for Sale**: Browse all available vehicles
- **Find Carpools**: Search for available rides
- **Insurance**: View insurance providers
- **Filters**: Search by price, make, model, date, location, etc.

### Carpool Dashboard 🚗 (Requires Car Registration)
- **Create Listings**: Offer rides with pricing
- **Manage Rides**: View and delete your listings
- **Driver Photos**: Required for safety

### Seller Dashboard 💰 (Requires Car Registration)
- **List Cars**: Post vehicles for sale or lease
- **Add Photos**: Up to 4 images per listing
- **Set Pricing**: Flexible pricing options
- **Track Listings**: View all your active listings

### Settings ⚙️
- **Car Management**: Add, edit, delete vehicles
- **Profile**: View account information
- **Dashboard Access**: See what features you've unlocked

## 📝 Important Notes

### Car Registration Rules:
- **Minimum required**: License Plate + Registration Number
- This unlocks Carpool and Seller dashboards
- Complete car details (make, model, etc.) are optional but recommended

### Photo Requirements:
- **Carpool Listings**: Driver photo required
- **Car Sale Listings**: At least 1 car photo required (up to 4 total)

### Database:
- Currently using **SQLite** for local testing
- Data stored in `db.sqlite3` file
- Easy to switch to **Firebase** later (see FIREBASE_SETUP.md)

## 🐛 Troubleshooting

### Server won't start?
```bash
# Check if port 8000 is already in use
python manage.py runserver 8080  # Try a different port
```

### Migrations error?
```bash
# Reset migrations (development only!)
rm db.sqlite3
python manage.py makemigrations
python manage.py migrate
```

### Can't log in?
```bash
# Create a new superuser
python manage.py createsuperuser
```

### Images not showing?
Make sure you've run:
```bash
python manage.py collectstatic
```

## 🚀 Next Steps

1. **Test the Features**: Create sample users, cars, and listings
2. **Customize Design**: Edit templates in `templates/` folder
3. **Add Insurance Providers**: Use admin panel to add insurance APIs
4. **Deploy**: Consider Heroku, PythonAnywhere, or AWS
5. **Add Firebase**: Follow FIREBASE_SETUP.md for production database

## 📚 Learn More

- **Full Documentation**: See README.md
- **Firebase Setup**: See FIREBASE_SETUP.md
- **Django Docs**: https://docs.djangoproject.com/
- **Bootstrap Docs**: https://getbootstrap.com/docs/

## 💡 Tips for Development

1. **Use Chrome DevTools** to inspect responsive design
2. **Check Django Debug Toolbar** for query optimization
3. **Use Django Shell** for testing: `python manage.py shell`
4. **Enable logging** in settings.py for debugging
5. **Create fixtures** for test data

## 🎉 You're All Set!

Your Automotive Platform is ready to use. Start by registering an account and exploring all the features.

**Happy Coding! 🚗💨**
