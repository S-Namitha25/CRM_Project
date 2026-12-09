CUSTOMER MANAGEMENT SYSTEM (CRM)
================================

This is a beginner-level CRM project using:
HTML, CSS, JavaScript, React, Python, Django and MySQL.

It does NOT use a separate REST API. Django serves the pages and receives normal
HTML form submissions. React is used for the customer search table and customer
form interactions.

FEATURES
--------
1. Dashboard with total, active and pending customers
2. Add customer
3. View customer list
4. Search customers (React)
5. Edit customer
6. Delete customer
7. MySQL database storage

IMPORTANT
---------
- Install Python and MySQL Server / MySQL Workbench first.
- Create a MySQL database named crm_db.
- Update the MySQL password in crm_project/settings.py.
- React and Babel are loaded from CDN, so internet access is needed when opening
  the pages. Django and MySQL run locally.
- This is a learning project. For a real business system, add authentication,
  stronger validation, permissions and production security settings.

STEP 1 - CREATE MYSQL DATABASE
------------------------------
Open MySQL Workbench and run:

    CREATE DATABASE crm_db;

STEP 2 - OPEN THE PROJECT
-------------------------
Extract the ZIP file.
Open PowerShell in the extracted CRM_Project_Beginner folder.

STEP 3 - CREATE AND ACTIVATE VIRTUAL ENVIRONMENT
-----------------------------------------------
    python -m venv env
    .\\env\\Scripts\\activate

STEP 4 - INSTALL PACKAGES
-------------------------
    pip install -r requirements.txt

If mysqlclient installation fails on your Windows computer, try:
    pip install pymysql

Then open crm_project/__init__.py and uncomment these two lines:
    import pymysql
    pymysql.install_as_MySQLdb()

Also make sure pymysql is installed.

STEP 5 - SET MYSQL PASSWORD
---------------------------
Open:
    crm_project/settings.py

Find the DATABASES section and change:
    'PASSWORD': 'your_mysql_password'

Use the password you created for your MySQL root user.

STEP 6 - CREATE DATABASE TABLES
-------------------------------
Run these commands from the folder containing manage.py:

    python manage.py makemigrations
    python manage.py migrate

STEP 7 - START THE WEBSITE
--------------------------
    python manage.py runserver

Open this address:
    http://127.0.0.1:8000/

STEP 8 - TRY THE PROJECT
------------------------
- Click Add Customer.
- Enter customer name, email, phone, company and status.
- Click Save Customer.
- Search by name, email or company in the dashboard.
- Click Edit to update a customer.
- Click Delete to remove a customer.

PROJECT STRUCTURE
-----------------
CRM_Project_Beginner/
|
|-- manage.py
|-- requirements.txt
|-- README.txt
|
|-- crm_project/
|   |-- __init__.py
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   |-- wsgi.py
|
|-- customers/
    |-- __init__.py
    |-- admin.py
    |-- apps.py
    |-- models.py
    |-- views.py
    |-- urls.py
    |-- migrations/
    |   |-- __init__.py
    |-- templates/
        |-- customers/
            |-- base.html
            |-- dashboard.html
            |-- customer_form.html
            |-- confirm_delete.html
    |-- static/
        |-- customers/
            |-- style.css

HOW THE PROJECT WORKS
---------------------
Browser -> Django URL -> Django View -> Customer Model -> MySQL
                                      |
                                      -> HTML template + React

- Model: creates the Customer database table.
- View: reads and saves customer details.
- URL: connects a browser address to a Django view.
- Template: displays the website.
- React: handles the interactive search and customer form fields.