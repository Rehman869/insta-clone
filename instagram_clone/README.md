# Instagram Clone

A Django-based Instagram clone with core social media features.

## Features

- **User Authentication**: Registration, login, logout
- **User Profiles**: Customizable profiles with bio, profile picture, and website
- **Posts**: Upload images with captions
- **Feed**: View posts from users you follow
- **Likes**: Like and unlike posts
- **Comments**: Add comments to posts
- **Follow/Unfollow**: Follow and unfollow other users
- **Responsive Design**: Mobile-friendly interface

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd instagram_clone
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

7. Open your browser and navigate to `http://127.0.0.1:8000`

## Usage

1. **Register**: Create a new account
2. **Login**: Sign in to your account
3. **Create Posts**: Upload images and add captions
4. **Follow Users**: Find and follow other users to see their posts in your feed
5. **Interact**: Like posts and add comments
6. **Customize Profile**: Update your profile information and profile picture

## Project Structure

```
instagram_clone/
├── instagram_clone/          # Main project directory
│   ├── settings.py           # Django settings
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py              # WSGI configuration
├── posts/                   # Posts app
│   ├── models.py            # Post, Comment, Follow models
│   ├── views.py             # Posts views
│   ├── forms.py             # Post and Comment forms
│   ├── urls.py              # Posts URLs
│   └── admin.py             # Posts admin configuration
├── users/                   # Users app
│   ├── models.py            # Profile model
│   ├── views.py             # User views
│   ├── forms.py             # User forms
│   ├── urls.py              # User URLs
│   └── admin.py             # User admin configuration
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── posts/              # Posts templates
│   └── users/              # User templates
├── static/                 # Static files
│   └── css/               # CSS files
├── media/                  # Media files
│   ├── profile_pics/       # Profile pictures
│   └── post_images/       # Post images
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Technologies Used

- **Backend**: Django 4.2.7
- **Frontend**: Bootstrap 5, Font Awesome
- **Database**: SQLite (development)
- **Image Processing**: Pillow
- **Forms**: Django Crispy Forms with Bootstrap5

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Commit your changes
5. Push to the branch
6. Create a Pull Request

## License

This project is for educational purposes only.
