# ModLand Backend

Backend of ModLand, an online fashion and clothing store built with Django.

This project provides the REST API for the frontend application (Next.js) and is designed with a modular architecture to support the core features of an e-commerce platform, including authentication, product management, shopping cart, and order processing.

> Project Status: 🚧 Active Development

---

## Features

Current and planned features include:

- Django Admin Panel
- User Authentication
- Product Management
- Category Management
- Shopping Cart
- Order Management
- REST API
- Modular Django Architecture

---

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite (Development)
- PostgreSQL (Production)

---

## Project Structure


ModLand-Backend/
│
├── backend/
│   ├── config/          # Project configuration
│   ├── apps/            # Django applications
│   ├── static/          # Static files
│   ├── media/           # Uploaded media
│   └── manage.py
│
├── requirements.txt
└── README.md


---

## Getting Started

### 1. Clone the repository

bash
git clone https://github.com/HaFa83/ModLand-Backend.git
cd ModLand-Backend


### 2. Create a virtual environment

bash
python -m venv venv


### 3. Activate the virtual environment

Windows

bash
venv\Scripts\activate


Linux / macOS

bash
source venv/bin/activate


### 4. Install dependencies

bash
pip install -r requirements.txt


### 5. Apply migrations

bash
python manage.py migrate


### 6. Create a superuser

bash
python manage.py createsuperuser


### 7. Run the development server

bash
python manage.py runserver


---

## Contributing

Contributions are welcome.

1. Create a new branch from develop.
2. Implement your changes.
3. Submit a Pull Request for review.

---

## Contact

If you have any questions, suggestions, or are interested in collaborating or licensing this project, feel free to get in touch.

📧 Email: h.fateminejad83@gmail.com

---

## License

License information will be added in a future release.
