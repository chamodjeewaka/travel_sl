# TravelMate – Discover, Explore and Experience Sri Lanka

## CS50W Web Programming with Python and JavaScript – Final Project

## 1. Project Overview

TravelMate is a full-stack travel discovery and trip-planning web application developed using Django, Python, JavaScript, HTML, and CSS. The main purpose of this project is to help users discover beautiful destinations in Sri Lanka, explore travel information, share their experiences through reviews, and organize their future trips in one convenient platform.

Sri Lanka is an island with a wide variety of tourist attractions, including historical places, beautiful beaches, mountains, waterfalls, wildlife parks, and cultural landmarks. However, travellers often need to visit several different websites to find destination information, read travel experiences, and organize their journeys.

TravelMate aims to make this process easier by bringing important travel-related features together in a single web application.

Users can browse destinations, view detailed information about places, register for an account, write reviews, save their travel interests, and plan their journeys. The application also provides an administrative interface that allows administrators to manage destination information and other website content.

TravelMate was developed as the final project for Harvard University's CS50's Web Programming with Python and JavaScript course (CS50W).

## 2. Project Objectives

The main objectives of TravelMate are:

- To provide a simple and user-friendly travel discovery platform.
- To promote Sri Lankan tourist destinations.
- To allow users to explore information about different destinations.
- To provide an interactive review system.
- To allow registered users to manage their travel activities.
- To help users organize their trips using a trip-planning feature.
- To provide a contact system for communication between visitors and the website team.
- To demonstrate practical knowledge of Django, JavaScript, database management, and front-end development.

## 3. Technologies Used

TravelMate was developed using the following technologies:

### Backend

**Python**

Python is the main programming language used to develop the application logic.

**Django**

Django is the primary web framework used for handling URL routing, database operations, authentication, form processing, application logic, and server-side rendering.

### Frontend

**HTML5**

HTML is used to create the structure of the website, including navigation bars, destination cards, forms, sections, and content layouts.

**CSS3**

CSS is used to design the visual appearance of the application. It provides styling for the navigation bar, hero sections, destination cards, buttons, forms, and responsive layouts.

**JavaScript**

JavaScript is used to improve the interactivity and user experience of the website.

### Database

**SQLite**

SQLite is used as the database during development. Django ORM is used to interact with database records without writing SQL queries for every operation.

### Additional Tools

- Git and GitHub for version control.
- Visual Studio Code for development.
- Django Admin for managing application data.
- Python virtual environments for dependency management.
- Gmail SMTP for sending contact messages through email.

## 4. Application Features

### 4.1 Home Page

The home page is the main entry point of TravelMate.

It introduces the purpose of the platform and provides an overview of the travel experiences available in Sri Lanka.

The home page includes:

- A hero section introducing TravelMate.
- Navigation links to important website pages.
- Popular destination cards.
- An introduction to the platform.
- A section highlighting travel planning.
- Recent reviews from the community.
- A contact section.

The destination cards allow users to navigate to individual destination pages to explore more information.

### 4.2 User Registration

TravelMate provides a registration system that allows new visitors to create accounts.

Registered users can access features that require authentication.

The registration process collects the necessary account information and creates a new user account.

Django's authentication system is used to manage user accounts securely.

### 4.3 User Login and Logout

Users who already have an account can log in using their credentials.

The application uses Django's authentication framework to verify user credentials and manage authenticated sessions.

Users can also log out when they finish using their accounts.

Authentication is important because certain application features are available only to registered users.

### 4.4 Destination Discovery

Destination discovery is one of the main features of TravelMate.

Users can browse different tourist destinations located throughout Sri Lanka.

Examples of destinations include:

- Sigiriya
- Ella
- Mirissa
- Galle
- Anuradhapura
- Colombo

Each destination can contain information such as:

- Destination name.
- Location.
- Category.
- Short description.
- Detailed description.
- Destination image.

Destination information is stored in the database and dynamically displayed using Django templates.

This makes it possible to add, update, and manage destinations without manually changing the HTML code every time.

### 4.5 Destination Details

Users can open individual destination pages to learn more about a particular location.

These pages provide additional information about the selected destination.

The destination detail page also provides access to related reviews and other destination-related functionality.

Dynamic URL routing is used to identify individual destinations.

### 4.6 Review System

TravelMate includes a review system that allows travellers to share their experiences.

Users can write reviews about destinations they have visited.

A review can include:

- Review title.
- Rating.
- Written feedback.
- Related destination.
- User information.

Reviews help other travellers understand what they can expect before visiting a particular destination.

Recent reviews are also displayed on the home page to make the website more informative and interactive.

### 4.7 Trip Planner

The trip-planning feature is designed to help users organize their travel activities.

Users can use the trip planner to organize destinations they are interested in visiting and manage their travel plans.

This feature supports the main objective of TravelMate by combining destination discovery with travel organization.

### 4.8 Contact System

TravelMate provides a contact form that allows visitors to send messages to the website team.

The form collects:

- Name.
- Email address.
- Message.

The backend processes submitted messages and uses Django's email functionality to send them through an SMTP email server.

Email credentials are configured using environment variables rather than being written directly into the source code.

This helps protect sensitive information.

### 4.9 Django Administration

The application uses Django's built-in administration interface.

Administrators can manage application data through the admin panel.

This includes managing destinations and other registered database records.

The admin panel makes it easier to maintain website content without directly editing database records.

## 5. Database Design

TravelMate uses Django models to represent application data.

The database stores information required for the main application features.

The main data entities include:

### Destination

The Destination model represents tourist destinations.

It stores information such as the destination name, location, category, descriptions, and image information.

### Review

The Review model stores user reviews related to destinations.

It connects reviews with the users who created them and the destinations being reviewed.

### User

The user system is based on Django authentication.

It stores account information and supports authentication-related functionality.

### Trip Planning Data

Trip-related information is managed through the application's trip-planning functionality and its associated database models.

Django ORM is used to create, retrieve, update, and delete database records.

Database migrations are used to apply model changes to the database structure.

## 6. Project Structure

The project is organized into Django applications and supporting files.

A simplified project structure is shown below:

```text
CSE_Travel/
│
├── manage.py
│
├── CSE_Travel/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── templates/
│   │   └── core/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── media/
│
├── templates/
│
├── requirements.txt
├── .gitignore
└── README.md
```

The exact structure may include additional files depending on the installed application features and configuration.

## 7. Installation and Setup

Follow these instructions to run TravelMate locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/chamodjeewaka/CSE_Travel.git
```

### Step 2: Open the Project Directory

```bash
cd CSE_Travel
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS and Linux:

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

If a requirements file is not available, install Django and the additional packages used by the project.

### Step 6: Configure Environment Variables

Create a `.env` file in the same directory as `manage.py`.

Example:

```env
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-google-app-password
```

Use a Gmail App Password rather than your normal Gmail password.

The `.env` file should not be committed to GitHub.

### Step 7: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 8: Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the terminal instructions to create the administrator account.

### Step 9: Run the Development Server

```bash
python manage.py runserver
```

### Step 10: Open the Application

Visit the following address in your browser:

```text
http://127.0.0.1:8000/
```

To access the Django administration interface:

```text
http://127.0.0.1:8000/admin/
```

## 8. Security Considerations

Security is an important part of the development process.

TravelMate uses Django's built-in authentication system to manage user login sessions and password handling.

CSRF protection is used for forms that submit data through POST requests.

Environment variables are used to store sensitive configuration information, such as email credentials.

The `.env` file should be excluded from version control using `.gitignore`.

The application should also be configured with appropriate production security settings before public deployment.

## 9. Responsive Design and User Experience

TravelMate is designed to provide a clean and accessible user experience.

The interface uses destination images, content sections, cards, navigation links, and interactive elements to make travel discovery easier.

CSS styling is used to organize content and improve readability.

Responsive design techniques help the interface adapt to different screen sizes, including desktop computers, tablets, and mobile devices.

The main objective is to make it easy for visitors to discover destinations and access the application's features.

## 10. Future Improvements

Although TravelMate provides the core functionality of a travel discovery and planning application, several improvements could be added in the future.

Possible improvements include:

- Interactive maps showing destination locations.
- Advanced destination search and filtering.
- Weather information for destinations.
- More detailed user profile management.
- Image uploads for user reviews.
- Improved trip itinerary management.
- Destination recommendation functionality.
- Integration with external travel services.
- Online booking functionality.
- Deployment using a production-ready hosting platform.

These improvements could make TravelMate a more comprehensive travel management platform.

## 11. Challenges and Learning Experience

Developing TravelMate provided an opportunity to apply the concepts learned throughout CS50W.

One of the main challenges was connecting the frontend interface with Django backend functionality.

Working with Django models and database migrations helped develop a better understanding of how web applications store and retrieve information.

Implementing authentication provided practical experience with user sessions and protected views.

Building dynamic destination pages helped demonstrate the advantages of Django templates and URL routing.

The review and trip-planning functionality also provided experience in designing database relationships and handling user-generated information.

Working with CSS and JavaScript improved understanding of frontend development and user interaction.

The email functionality provided additional experience with SMTP configuration and environment variables.

Overall, the project helped strengthen practical knowledge of full-stack web development.

## 12. Academic Information

**Project Name:** TravelMate

**Course:** CS50's Web Programming with Python and JavaScript (CS50W)

**Institution:** Harvard University

**Project Type:** Final Project

**Main Programming Language:** Python

**Framework:** Django

**Frontend Technologies:** HTML, CSS, JavaScript

**Database:** SQLite

**Version Control:** Git and GitHub

**GitHub Repository:** https://github.com/chamodjeewaka/CSE_Travel

## 13. Conclusion

TravelMate is a travel discovery and trip-planning web application created to make exploring Sri Lanka easier and more convenient.

By combining destination information, user authentication, reviews, trip planning, and contact functionality, the application provides a single platform for travellers to discover places and organize their journeys.

The development of TravelMate demonstrates the practical use of Django, Python, JavaScript, HTML, CSS, database management, authentication, and version control.

This project represents the knowledge and skills developed during CS50W and provides a foundation for future improvements and additional travel-related features.

**TravelMate – Discover. Explore. Experience.**

Thank you for exploring TravelMate!
