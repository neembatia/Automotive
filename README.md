# Automotive Platform - Django Web Application

A comprehensive automotive platform built with Django that allows users to buy/sell cars, find carpool rides, and access insurance services.

## Features

### 🎯 Four-Dashboard System

1. **Customer Dashboard** (Default - Available to all registered users)
   - Browse cars for sale
   - Find carpool rides
   - Access insurance providers
   - View all marketplace offerings

2. **Carpool Dashboard** (Requires car registration)
   - Create carpool listings
   - Manage your rides
   - Set pricing and availability
   - Track bookings

3. **Seller Dashboard** (Requires car registration)
   - List cars for sale or lease
   - Upload car photos
   - Manage pricing
   - Track your listings

4. **Settings Page**
   - Register vehicles (license plate & registration number required)
   - Add complete car details
   - Manage profile information

### 🚗 Key Functionalities

- **User Registration & Authentication**
  - Secure user registration with email validation
  - Login/logout functionality
  - Profile management

- **Car Management**
  - Basic registration (license plate + registration number)
  - Detailed car information (make, model, year, color, size, condition, mileage)
  - Edit and delete cars

- **Car Sales**
  - Post cars for sale or lease
  - Upload multiple images (up to 4)
  - Filter by make, model, price, condition, sale type
  - Real-time listing updates

- **Carpool Service**
  - Create carpool listings with driver photo
  - View available rides with filters
  - Filter by date, location, car size, available seats
  - Live updating view of availability

- **Insurance Integration**
  - Display insurance providers
  - API endpoint integration ready
  - Direct links to insurance partners

## Tech Stack

- **Backend**: Django 4.2+
- **Frontend**: Bootstrap 5.3, Font Awesome 6.4
- **Database**: SQLite (local testing), Firebase (production ready)
- **Image Handling**: Pillow
- **Firebase Integration**: Firebase Admin SDK

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd automotive_platform
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` with your settings:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` to access the application.

## Project Structure

```
automotive_platform/
├── automotive_platform/       # Project configuration
│   ├── __init__.py
│   ├── settings.py           # Main settings file
│   ├── urls.py               # URL routing
│   ├── wsgi.py
│   └── asgi.py
├── core/                      # Main application
│   ├── models.py             # Database models
│   ├── views.py              # View functions
│   ├── forms.py              # Form definitions
│   ├── urls.py               # App URL routing
│   └── admin.py              # Admin configuration
├── templates/                 # HTML templates
│   ├── base.html
│   ├── home.html
│   ├── registration/         # Auth templates
│   ├── dashboards/           # Dashboard templates
│   └── ...
├── static/                    # Static files (CSS, JS, images)
├── media/                     # User uploads
│   ├── cars/
│   └── drivers/
├── manage.py
└── requirements.txt
```

## Database Models

### User (Extended Django User)
- Username, email, password (built-in)
- Phone number, address, date of birth
- Profile picture
- `has_car_registered` flag for dashboard access

### Car
- Owner (ForeignKey to User)
- License plate & registration number (required)
- Make, model, year, color, size, condition, mileage (optional)

### CarForSale
- Car reference
- Seller (ForeignKey to User)
- Sale type (Sale/Lease)
- Price, description
- Up to 4 images

### CarpoolListing
- Car and driver references
- Driver photo (required)
- Route (departure location & destination)
- Date and time
- Seat availability and pricing
- Status tracking

### CarpoolBooking
- Carpool reference
- Passenger information
- Seats booked
- Booking status

### InsuranceProvider
- Name, API endpoint
- Logo and description
- Active status

## Firebase Integration (Future)

### Setting up Firebase

1. **Create Firebase Project**
   - Go to [Firebase Console](https://console.firebase.google.com/)
   - Create a new project
   - Enable Firestore Database

2. **Get Firebase Credentials**
   - In Project Settings, go to "Service accounts"
   - Click "Generate new private key"
   - Save the JSON file as `firebase-credentials.json` in the project root

3. **Update Settings**
   
   In `automotive_platform/settings.py`, update:
   ```python
   FIREBASE_CONFIG = {
       'apiKey': 'your-api-key',
       'authDomain': 'your-project.firebaseapp.com',
       'databaseURL': 'https://your-project.firebaseio.com',
       'projectId': 'your-project-id',
       'storageBucket': 'your-project.appspot.com',
       'messagingSenderId': 'your-sender-id',
       'appId': 'your-app-id'
   }
   ```

4. **Switch Database Backend**
   
   To use Firebase instead of SQLite, you'll need to:
   - Install `djongo` or use Firebase Admin SDK for custom database operations
   - Update the `DATABASES` setting in `settings.py`
   
   Example with custom Firebase integration:
   ```python
   # Custom Firebase database backend
   import firebase_admin
   from firebase_admin import credentials, firestore
   
   cred = credentials.Certificate(FIREBASE_CREDENTIALS_PATH)
   firebase_admin.initialize_app(cred)
   db = firestore.client()
   ```

### Firebase Storage for Media Files

To use Firebase Storage for user uploads:

```python
# Install django-storages
pip install django-storages[google]

# Update settings.py
DEFAULT_FILE_STORAGE = 'storages.backends.gcloud.GoogleCloudStorage'
GS_BUCKET_NAME = 'your-bucket-name'
```

## Usage Guide

### For Regular Users

1. **Register an Account**
   - Click "Register" and fill in your details
   - Required: username, email, password

2. **Access Customer Dashboard**
   - Browse cars for sale
   - Search for carpool rides
   - View insurance options

3. **Register Your Car** (Optional - to unlock more features)
   - Go to Settings
   - Add car with license plate and registration number
   - Optionally add complete car details

### For Car Owners (Carpooling)

1. **Register Your Car** in Settings
2. **Access Carpool Dashboard**
3. **Create Carpool Listing**:
   - Select your car
   - Upload driver photo (required)
   - Set route, date, time
   - Set seat availability and pricing

### For Sellers

1. **Register Your Car** in Settings with complete details
2. **Access Seller Dashboard**
3. **Create Sale Listing**:
   - Select your car
   - Choose sale type (Sale/Lease)
   - Set price and description
   - Upload car photos (at least 1 required)

## Admin Panel

Access the admin panel at `http://localhost:8000/admin`

Features:
- Manage users, cars, listings
- View and moderate content
- Add insurance providers
- Manage bookings

## API Endpoints (Future Enhancement)

The project is ready for REST API integration. Consider adding:
- Django REST Framework
- Token authentication
- API endpoints for mobile apps

## Testing

Currently using local SQLite database for testing. To test:

1. Create test users
2. Register cars with different details
3. Create various listings
4. Test filtering and search
5. Verify dashboard access controls

## Security Notes

- Change `SECRET_KEY` in production
- Set `DEBUG = False` in production
- Configure `ALLOWED_HOSTS` properly
- Use HTTPS in production
- Secure Firebase credentials
- Implement proper authentication for insurance API calls

## Future Enhancements

- [ ] Payment integration for carpools and car purchases
- [ ] Real-time chat between buyers/sellers
- [ ] Rating and review system
- [ ] Email notifications
- [ ] SMS verification
- [ ] Advanced search with maps
- [ ] Mobile app (React Native/Flutter)
- [ ] Booking confirmation system
- [ ] Analytics dashboard
- [ ] Admin moderation tools

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
- Create an issue on GitHub
- Contact: support@automotiveplatform.com

## Acknowledgments

- Bootstrap for responsive design
- Font Awesome for icons
- Django community for excellent documentation
- Firebase for scalable backend infrastructure

---

**Note**: This application is currently using SQLite for local development and testing. Firebase integration is configured and ready to be activated when you're ready to connect to your Firebase project.
