# HelpDesk Lite

A Django-based IT Help Desk Ticketing System designed to help organisations manage customer support requests, assign technicians and track issue resolution.

## Project Overview

HelpDesk Lite provides a central platform where customers can report technical problems while IT support technicians manage, assign and resolve tickets.

## Features

### Customer Features
- User registration and login.
- Customer dashboard.
- Submit support tickets.
- Select ticket categories and priorities.
- View and track submitted tickets.
- View ticket details.

### Technician Features
- Dedicated technician dashboard.
- View all support tickets.
- Assign tickets to technicians.
- View assigned tickets.
- Update ticket status.
- Monitor ticket statistics.

### Additional Features
- Role-based access control using Django Groups.
- Authentication and authorization.
- Django administration panel.
- Responsive blue-and-white interface.
- Ticket priority and status badges.

## Technologies Used
- Python
- Django
- SQLite
- HTML5
- CSS3
- Git
- GitHub

## Installation

1. Clone the repository:
   git clone https://github.com/bishop350/helpdesk-lite.git

2. Enter the project directory:
   cd helpdesk-lite

3. Create a virtual environment:
   python -m venv venv

4. Activate it:
   .\venv\Scripts\Activate.ps1

5. Install dependencies:
   pip install -r requirements.txt

6. Apply migrations:
   python manage.py migrate

7. Create an administrator:
   python manage.py createsuperuser

8. Start the server:
   python manage.py runserver

Visit http://127.0.0.1:8000/ in your browser.

## Project Structure

- accounts/ - User authentication and accounts.
- tickets/ - Ticket management functionality.
- config/ - Django project configuration.
- static/ - CSS and static files.
- templates/ - Shared HTML templates.
- manage.py - Django management utility.

## Future Improvements
- Email notifications.
- Ticket search and filtering.
- Ticket activity history.
- REST API integration.
- PostgreSQL integration.
- Production deployment.

## Author

Ujah Solomon Bishop

GitHub: https://github.com/bishop350

HelpDesk Lite - Simplifying IT Support Management.
