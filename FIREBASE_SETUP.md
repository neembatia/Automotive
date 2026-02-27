# Firebase Integration Guide

This guide explains how to connect your Django Automotive Platform to Firebase.

## Overview

The application is currently configured to use SQLite for local development. This guide will help you switch to Firebase when you're ready.

## Prerequisites

1. A Google account
2. Access to Firebase Console
3. Firebase Admin SDK installed (`pip install firebase-admin`)

## Step-by-Step Firebase Setup

### 1. Create Firebase Project

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click "Add project" or "Create a project"
3. Enter project name (e.g., "automotive-platform")
4. Enable Google Analytics (optional)
5. Click "Create project"

### 2. Enable Firestore Database

1. In Firebase Console, go to "Firestore Database"
2. Click "Create database"
3. Choose "Start in production mode" or "test mode" (for development)
4. Select a Cloud Firestore location (choose closest to your users)
5. Click "Enable"

### 3. Get Firebase Credentials

#### For Web Configuration:

1. In Project Overview, click the web icon (</>) to add a web app
2. Register your app (enter a nickname)
3. Copy the Firebase configuration object:
   ```javascript
   const firebaseConfig = {
     apiKey: "your-api-key",
     authDomain: "your-project.firebaseapp.com",
     databaseURL: "https://your-project.firebaseio.com",
     projectId: "your-project-id",
     storageBucket: "your-project.appspot.com",
     messagingSenderId: "your-sender-id",
     appId: "your-app-id"
   };
   ```

#### For Server-Side (Django):

1. Go to Project Settings → Service Accounts
2. Click "Generate new private key"
3. Download the JSON file
4. Save it as `firebase-credentials.json` in your project root
5. **IMPORTANT**: Add this file to `.gitignore` (already done)

### 4. Configure Django Settings

Update `automotive_platform/settings.py`:

```python
# Firebase Configuration
FIREBASE_CONFIG = {
    'apiKey': 'your-api-key',
    'authDomain': 'your-project.firebaseapp.com',
    'databaseURL': 'https://your-project.firebaseio.com',
    'projectId': 'your-project-id',
    'storageBucket': 'your-project.appspot.com',
    'messagingSenderId': 'your-sender-id',
    'appId': 'your-app-id'
}

# Path to Firebase service account key
FIREBASE_CREDENTIALS_PATH = os.path.join(BASE_DIR, 'firebase-credentials.json')
```

### 5. Initialize Firebase in Django

Create a new file `automotive_platform/firebase_config.py`:

```python
import firebase_admin
from firebase_admin import credentials, firestore, storage
from django.conf import settings

# Initialize Firebase Admin
def initialize_firebase():
    if not firebase_admin._apps:
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)
        firebase_admin.initialize_app(cred, {
            'storageBucket': settings.FIREBASE_CONFIG['storageBucket']
        })
    return firestore.client()

# Get Firestore database
db = initialize_firebase()

# Get Storage bucket
bucket = storage.bucket()
```

### 6. Using Firebase with Django Models

You have two options:

#### Option A: Keep Django ORM with PostgreSQL/MySQL

Use Firebase only for specific features (like file storage):

```python
# Use Firebase Storage for media files
from automotive_platform.firebase_config import bucket

def upload_to_firebase(file, path):
    blob = bucket.blob(path)
    blob.upload_from_file(file)
    blob.make_public()
    return blob.public_url
```

#### Option B: Use Firestore as Primary Database

This requires custom model managers. Create `core/firebase_models.py`:

```python
from automotive_platform.firebase_config import db
from datetime import datetime

class FirebaseModel:
    collection_name = None
    
    def __init__(self, **kwargs):
        self.data = kwargs
        self.id = kwargs.get('id')
    
    @classmethod
    def create(cls, **kwargs):
        doc_ref = db.collection(cls.collection_name).document()
        kwargs['created_at'] = datetime.now()
        kwargs['updated_at'] = datetime.now()
        doc_ref.set(kwargs)
        return cls(id=doc_ref.id, **kwargs)
    
    @classmethod
    def get(cls, doc_id):
        doc = db.collection(cls.collection_name).document(doc_id).get()
        if doc.exists:
            return cls(id=doc.id, **doc.to_dict())
        return None
    
    @classmethod
    def all(cls):
        docs = db.collection(cls.collection_name).stream()
        return [cls(id=doc.id, **doc.to_dict()) for doc in docs]
    
    def update(self, **kwargs):
        kwargs['updated_at'] = datetime.now()
        db.collection(self.collection_name).document(self.id).update(kwargs)
        self.data.update(kwargs)
    
    def delete(self):
        db.collection(self.collection_name).document(self.id).delete()

# Example: Car model
class FirebaseCar(FirebaseModel):
    collection_name = 'cars'
```

### 7. Firebase Storage for Media Files

Install additional package:
```bash
pip install django-storages[google]
```

Update `settings.py`:

```python
# Media files storage
DEFAULT_FILE_STORAGE = 'storages.backends.gcloud.GoogleCloudStorage'
GS_BUCKET_NAME = settings.FIREBASE_CONFIG['storageBucket'].replace('.appspot.com', '')
GS_PROJECT_ID = settings.FIREBASE_CONFIG['projectId']
GS_CREDENTIALS = credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)
```

### 8. Security Rules

Set up Firestore Security Rules in Firebase Console:

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Users can only read/write their own data
    match /users/{userId} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
    
    // Anyone can read cars for sale
    match /cars_for_sale/{carId} {
      allow read: if true;
      allow write: if request.auth != null;
    }
    
    // Carpool listings
    match /carpool_listings/{listingId} {
      allow read: if true;
      allow write: if request.auth != null;
    }
  }
}
```

Set up Storage Security Rules:

```javascript
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    match /cars/{allPaths=**} {
      allow read: if true;
      allow write: if request.auth != null;
    }
    
    match /drivers/{allPaths=**} {
      allow read: if true;
      allow write: if request.auth != null;
    }
  }
}
```

## Recommended Approach

For your use case, we recommend:

1. **Keep Django ORM with PostgreSQL/MySQL** for structured data (users, cars, listings)
   - Easier migrations and admin panel
   - Better for complex queries and relationships
   - Mature ecosystem and tooling

2. **Use Firebase for:**
   - File storage (car images, driver photos)
   - Real-time features (live carpool availability)
   - Push notifications
   - Analytics

3. **Hybrid Setup Example:**

```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'automotive_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# Use Firebase for storage
DEFAULT_FILE_STORAGE = 'storages.backends.gcloud.GoogleCloudStorage'
```

## Testing Firebase Integration

1. Test file uploads:
```python
from automotive_platform.firebase_config import bucket

# Upload a test file
blob = bucket.blob('test/test.txt')
blob.upload_from_string('Hello Firebase!')
blob.make_public()
print(blob.public_url)
```

2. Test Firestore operations:
```python
from automotive_platform.firebase_config import db

# Add a test document
doc_ref = db.collection('test').document('test_doc')
doc_ref.set({'message': 'Hello Firestore!'})

# Read it back
doc = doc_ref.get()
print(doc.to_dict())
```

## Deployment Considerations

When deploying to production:

1. **Environment Variables**: Store Firebase credentials as environment variables
2. **Security**: Never commit `firebase-credentials.json` to version control
3. **Backup**: Set up automated Firestore backups
4. **Monitoring**: Enable Firebase Performance Monitoring
5. **Budget**: Set up billing alerts in Firebase Console

## Troubleshooting

### Common Issues:

1. **"firebase_admin has no _apps" error**
   - Solution: Make sure Firebase is initialized only once

2. **"Permission denied" errors**
   - Solution: Check your Firestore security rules

3. **Storage upload fails**
   - Solution: Verify storage bucket name and permissions

4. **Slow queries**
   - Solution: Add Firestore indexes in Firebase Console

## Resources

- [Firebase Documentation](https://firebase.google.com/docs)
- [Firebase Admin Python SDK](https://firebase.google.com/docs/admin/setup)
- [Django Storages Documentation](https://django-storages.readthedocs.io/)
- [Firestore Data Modeling](https://firebase.google.com/docs/firestore/data-model)

## Need Help?

If you encounter issues:
1. Check Firebase Console logs
2. Review Django logs
3. Consult Firebase documentation
4. Ask in Firebase community forums

---

**Next Steps**: Once Firebase is set up, you can start migrating specific features one at a time, testing thoroughly before moving to production.
