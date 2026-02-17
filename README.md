# Kenya Fertilizer Advisory - Django-React Project

CRITICAL: first step: git clone, then create a `logs` folder in your cource/root directory & `lumberjack.log` file within it

This folder contains Django models, serializers, views, and URL configurations that match the TypeScript interfaces in the frontend.

## Setup Instructions

1. **Create a Django project** (if you haven't already):

   ```bash
   django-admin startproject kalrofertilizeradvisory
   cd kalrofertilizeradvisory
   python manage.py startapp core
   ```

2. **Copy the files** from this folder to your Django app:
   - `models.py` → `core/models.py`
   - `serializers.py` → `core/serializers.py`
   - `views.py` → `core/views.py`
   - `urls.py` → `core/urls.py`
   - `admin.py` → `core/admin.py`

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Update project settings** (`config/settings.py`):

   ```python
   INSTALLED_APPS = [
       # ...existing apps...
       'rest_framework',
       'corsheaders',
       'recommender',
   ]

   MIDDLEWARE = [
       'corsheaders.middleware.CorsMiddleware',
       # ...other middleware...
   ]

   # Allow frontend to connect
   CORS_ALLOWED_ORIGINS = [
       "http://localhost:8080",
   ]

   REST_FRAMEWORK = {
       'DEFAULT_PERMISSION_CLASSES': [
           'rest_framework.permissions.AllowAny', # can be chnagede later to allow for Basic Auth or simpeljwt
       ],
   }
   ```

5. **Include URLs** in `kalrofertilizeradvisory/urls.py`:

   ```python
   from django.contrib import admin
   from django.urls import path, include

   urlpatterns = [
       path('admin/', admin.site.urls),
       path('api/', include('core.urls')),
   ]
   ```

6. **Run migrations**:

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create a superuser** for admin access:

   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Locations

- `GET /api/locations/counties/` - List all counties
- `GET /api/locations/counties/{id}/sub-counties/` - Get sub-counties for a county
- `GET /api/locations/sub-counties/?county={name}` - Filter sub-counties by county name
- `GET /api/locations/sub-counties/{id}/wards/` - Get wards for a sub-county
- `GET /api/locations/wards/?sub_county={name}` - Filter wards by sub-county name
- `GET /api/locations/wards/{id}/` - Get ward details
- `GET /api/locations/wards/{id}/climate/` - Get climate data for a ward
- `GET /api/locations/wards/search/?q={query}` - Search wards
- `GET /api/locations/wards/nearest/?lat={lat}&lng={lng}` - Find nearest ward

### Crops

- `GET /api/crops/` - List all crops
- `GET /api/crops/?category={id}` - Filter crops by category
- `GET /api/crops/categories/` - List crop categories
- `GET /api/crops/{id}/` - Get crop details
- `GET /api/crops/{id}/suitability/?ward_id={id}` - Get crop suitability for a ward
- `GET /api/crops/search/?q={query}` - Search crops
- `GET /api/crops/suitable/?ward_id={id}` - Get suitable crops for a ward

### Soil Tests

- `GET /api/soil-tests/` - List soil tests
- `GET /api/soil-tests/?ward_id={id}` - Filter by ward
- `POST /api/soil-tests/` - Create soil test
- `GET /api/soil-tests/{id}/` - Get soil test
- `PATCH /api/soil-tests/{id}/` - Update soil test
- `DELETE /api/soil-tests/{id}/` - Delete soil test
- `GET /api/soil-tests/latest/?ward_id={id}&field_name={name}` - Get latest for field

### Fertilizers

- `GET /api/fertilizers/` - List all fertilizers
- `GET /api/fertilizers/?crop={id}` - Filter by recommended crop

### Recommendations

- `GET /api/recommendations/` - List saved recommendations
- `POST /api/recommendations/generate/` - Generate a recommendation
- `POST /api/recommendations/bulk/` - Generate multiple recommendations
- `GET /api/recommendations/{uuid}/` - Get recommendation
- `POST /api/recommendations/{uuid}/save/` - Save a recommendation

## Frontend Integration

Set the API URL in your frontend `.env` file:

```
VITE_API_BASE_URL=http://localhost:8000/api
```

The frontend is already configured to use this environment variable.

## Data Population

After setting up, populate initial data via Django Admin:

1. Go to http://localhost:8000/admin/
2. Add Counties, Sub-Counties, and Wards
3. Add Crop Categories and Crops
4. Add Fertilizers
5. Add Seasonal Patterns for wards (optional but recommended)

Or use Django fixtures/management commands for bulk data import (I've attached some scripts to help one do so.

# kalrofertilizeradvisory

## For React Frontend

# Step 1: Navigate to the project directory.

cd <YOUR_PROJECT_NAME>

# Step 2: Install the necessary dependencies.

npm i

# Step 3: Start the development server with auto-reloading and an instant preview.

npm run dev

```

```
