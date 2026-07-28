# RecycleLink EcoCommerce Platform

RecycleLink is a bilingual e-commerce platform that connects people who want
to buy, sell, and recycle reusable materials and eco-friendly products. The
application is built with Django and provides product discovery, shopping,
supplier location, and community features in English and Burmese.

## Academic Project

RecycleLink was developed as a **Special Project at the Myanmar Institute of
Information Technology (MIIT)** during Semester I of the 2024–2025 academic
year. It was submitted in partial fulfillment of the requirements for the
**Bachelor of Engineering (Honours) degree in Computer Science and
Engineering**.

The project explores how an online marketplace can connect individuals,
businesses, and recycling suppliers. Its goal is to make it easier to buy
recycled products, sell recyclable waste, reduce landfill disposal, and
encourage a circular economy in Myanmar.

## Team Members

| Name | Student ID |
| --- | --- |
| Hsu Myat Thandar | 2021-MIIT-CSE-012 |
| Khin Myat Thu | 2021-MIIT-CSE-020 |
| Lin Lae Phyu | 2021-MIIT-CSE-028 |

### Project Supervisor

**Daw Yin Myo Kay Khine Thaw**  
Myanmar Institute of Information Technology

## Features

- Buy and sell recycled or reusable products
- Browse products by category and subcategory
- Search and filter product listings
- User registration, authentication, and profiles
- Shopping cart, wishlist, checkout, and order history
- Product stock checking
- English and Burmese interfaces
- Supplier directory and nearest-supplier lookup
- Location tracking and shipping information
- Community posts and recycling videos
- Recycling chatbot
- Admin interface for managing platform data

## Technology Stack

- Python 3
- Django 5
- SQLite
- Django Channels
- Django CKEditor
- HTML, CSS, and JavaScript
- NLTK

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/khinmyatthu2193/RecycleLink-EcoCommerce-Platform.git
cd RecycleLink-EcoCommerce-Platform
```

### 2. Create and activate a virtual environment

Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the environment

Copy `.env.example` to `.env`, then replace the example value with a secure
secret key. Export it in your shell before running Django.

Windows PowerShell:

```powershell
$env:DJANGO_SECRET_KEY="your-secure-secret-key"
```

macOS or Linux:

```bash
export DJANGO_SECRET_KEY="your-secure-secret-key"
```

### 5. Prepare the database

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Run the application

```bash
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in a browser. The administration interface is
available at <http://127.0.0.1:8000/admin/>.

## Project Structure

```text
RecycleLink-EcoCommerce-Platform/
├── link/           # Models, views, routes, templates, and application logic
├── recycle/        # Django project configuration
├── static/         # CSS, JavaScript, images, and videos
├── media/          # Product and user-uploaded media
├── products/       # Product-related image assets
├── manage.py
└── requirements.txt
```

## Development Notes

- The local SQLite database is excluded from version control.
- Uploaded media currently uses Django's local filesystem storage.
- Django Channels uses an in-memory channel layer, which is intended for local
  development rather than a multi-process production deployment.
- Set `DEBUG`, `ALLOWED_HOSTS`, storage, and production secrets appropriately
  before deploying.

## Acknowledgements

The team gratefully acknowledges the Myanmar Institute of Information
Technology and the Government of the Union of Myanmar for supporting this
Special Project.

Special thanks are extended to:

- **Daw Yin Myo Kay Khine Thaw**, Project Supervisor, for her guidance,
  advice, close supervision, and support throughout the project
- **Dr. Win Aye**, Rector of MIIT
- **Dr. Myat Thuzar Tun**, Pro-Rector and Instructor-in-Charge of MIIT
- **Dr. Khaing Nyunt Myaing**, Pro-Rector of MIIT
- The professors and faculty members of MIIT who provided feedback and advice
  during the project's presentations and development

## License

This project is available under the [MIT License](LICENSE).
