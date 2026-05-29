# SherlockAI Backend Assignment

## Features

* Custom User Model
* JWT Authentication
* Google OAuth Login
* Protected APIs
* Cryptocurrency APIs
* Weather API Integration
* Django Admin Panel

## Technologies Used

* Python
* Django
* Django REST Framework
* Simple JWT
* Google OAuth
* Binance API
* Singapore Weather API

## Setup Instructions

### 1. Clone Repository

```bash
git clone <repository_url>
cd Sherlock_assignment
```

### 2. Create Virtual Environment

```bash
python -m venv env
source env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create Environment Variables

Create a `.env` file in the project root and add:

```env
GOOGLE_CLIENT_ID=your_google_client_id
```

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Start Development Server

```bash
python manage.py runserver
```

## Authentication

### Generate JWT Token

Login using:

```http
POST /api/accounts/login/
```

Example Request:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

The response returns:

```json
{
    "access": "<jwt_access_token>",
    "refresh": "<jwt_refresh_token>"
}
```

Use the access token in the Authorization header:

```text
Authorization: Bearer <access_token>
```

## Google OAuth Setup

To test Google Signup/Login:

1. Create a Google OAuth Client ID in Google Cloud Console.
2. Add the Client ID to the `.env` file.
3. Open:

```text
/api/accounts/google_signup/
```

4. Sign in with a Google account.

## API Endpoints

### Authentication

POST /api/accounts/register/

POST /api/accounts/login/

POST /api/accounts/google-login/

### Cryptocurrency APIs

GET /api/crypto_coins/all_coins/

GET /api/crypto_coins/coin_detail/<symbol>/

GET /api/crypto_coins/coin_graph/<symbol>/

### Weather API

GET /api/weather/weather_details/

## Notes

* Coin symbols are case-insensitive.
* Cryptocurrency data is fetched live from Binance API.
* Weather data is fetched live from the Singapore Government Weather API.
* No cryptocurrency or weather data is stored in the database.
* Google Client ID must be supplied through the `.env` file.


