# Voting System featuring Face Recognition

Online voting application developed in a team setup, at university. Using the application, a user can create an account and vote in one of the available elections. The elections are created and populated by admins using a special admin view.

Being a voting application we made it as secure as possible. In order to be able to vote you need to be logged in, verify your email and provide all required data (the data is checked for validity) such as CNP (Romania's Social Security Number), name, profile picture, etc. Moreover, when pressing the "vote now" button the system will take a photo using the webcam and check that the face matches the one provided in the profile picture. In case no profile picture is present or the user does not have a webcam, the vote is discarded.

The application uses an MVP (Model View Presenter) architecture implemented using Django + Python. The front-end was developed using basic HTML, CSS (Bootstrap 4) and JS. All the information is saved in MongoDB (which we ran in a separate docker container).

## Features

- User registration and authentication
- Email verification
- Profile management with picture upload
- Face recognition for secure voting
- Admin panel for managing elections and candidates
- Real-time voting results
- Secure voting process with webcam verification

## Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.7 or higher
- pip (Python package installer)
- Webcam (for face recognition feature)
- Git (optional, for cloning the repository)

## Setup Instructions

### Step 1: Clone or Download the Repository

```bash
git clone <repository-url>
cd voting-system
```

Or download and extract the ZIP file to your desired location.

### Step 2: Create a Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** Installing `dlib` and `face-recognition` may require additional system dependencies:

- **Windows:** You may need to install CMake and Visual Studio Build Tools
- **macOS:** You may need to install CMake using `brew install cmake`
- **Linux:** You may need to install `cmake`, `libboost-all-dev`, and `python3-dev`

If you encounter issues, refer to the [dlib installation guide](http://dlib.net/compile.html).

### Step 4: Configure Environment Variables

Set up your email credentials for email verification (optional but recommended):

```bash
# On Windows (PowerShell)
$env:EMAIL_USER = "your-email@gmail.com"
$env:EMAIL_PASSWORD = "your-app-password"

# On macOS/Linux
export EMAIL_USER="your-email@gmail.com"
export EMAIL_PASSWORD="your-app-password"
```

**Note:** For Gmail, you'll need to generate an [App Password](https://support.google.com/accounts/answer/185833).

### Step 5: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create a Superuser Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 7: Load Sample Data (Optional)

If you want to populate the database with sample data:

```bash
python pupulate_db.py
```

Or use bulk create:

```bash
python bulk_create.py
```

### Step 8: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 9: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

### Step 10: Access the Application

- **Main Site:** `http://127.0.0.1:8000/`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`

Log in to the admin panel with your superuser credentials to create elections and manage candidates.

## Usage

1. **Register a User Account:** Navigate to the registration page and create an account
2. **Verify Email:** Check your email for a verification link (if email is configured)
3. **Complete Profile:** Upload a profile picture and fill in required information
4. **Browse Elections:** View available elections on the dashboard
5. **Cast Your Vote:** Select a candidate and verify your identity via webcam
6. **View Results:** Check election results after voting closes

## Project Structure

- `voting/` - Main voting application (models, views, templates)
- `users/` - User authentication and profile management
- `voting_system/` - Django project settings and configuration
- `media/` - User-uploaded files (profile pictures, candidate photos)
- `static/` - CSS, JavaScript, and static assets
- `templates/` - HTML templates

## Troubleshooting

- **Face Recognition Issues:** Ensure your webcam is connected and permissions are granted
- **Email Not Sending:** Verify your email credentials and app password
- **Database Errors:** Try deleting `db.sqlite3` and running migrations again
- **Static Files Not Loading:** Run `python manage.py collectstatic` again

## Security Notes

- Change `DEBUG = False` in production
- Update `ALLOWED_HOSTS` in `settings.py` for deployment
- Use environment variables for sensitive data
- Never commit credentials to version control

## Technologies Used

- **Backend:** Django 2.2.8, Python
- **Frontend:** HTML5, CSS3, Bootstrap 4, JavaScript
- **Database:** SQLite (default), MongoDB support via Djongo
- **Face Recognition:** dlib, face-recognition library
- **Image Processing:** Pillow, NumPy

## License

This project was developed for educational purposes at university. 
