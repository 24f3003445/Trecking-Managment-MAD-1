# Trecking-Mnagment-MAD-1
This is a Trekking Management Application web application that allows Admin, Trek Staff, and Users (Trekkers) to interact with the system based on their roles.

The Trekking Management Portal is a web application that is made for the IITM MAD 1 course syllabus. This portal is used by Admins and Trek Staff who're Guides and Users who are Trekkers to manage and book trekking trips easily.

The Trekking Management Portal has some rules to follow. For this project we did not use core JavaScript for the logic. The Trekking Management Portal handles all the work, checks and routing, on the server side. We set up the database in a way so that it works automatically without anyone having to do it manually. The Trekking Management Portal is made to be easy to use for Admins, Trek Staff and Users.

# Tech Stack
->Backend: Python, Flask
->Database: SQLite with Flask-SQLAlchemy ORM
->Frontend: HTML5, CSS, Jinja2 Templating, Bootstrap (via CDN)
->Security: Werkzeug Security (cryptographic password hashing)

# Core Features & Role-Based Access
1. Admin Module
Pre-created Account: The Admin account is programmatically injected into the system on the first run (Admins cannot self-register).
Dashboard: Displays total treks, registered users, staff, and overall bookings.
Trek Management: Admins can create, edit, remove, and manage trekking routes.
Staff Management: Admins approve pending staff registrations, assign staff to specific trek slots, and have the ability to blacklist bad users(staff+customers).

2. Trek Staff Module
Restricted Access: Trek staff can only view and interact with treks explicitly assigned to them by an Admin.
Slot Management: Staff can update the available slots and change the status of their assigned batches (Open, Closed, Completed).
Manifest Viewer: Staff can view the participant list of all registered trekkers for their specific runs.

3. User (Trekker) Module
Browsing & Filtering: Trekkers can view open treks and filter them dynamically based on difficulty and location.
Secure Booking Engine: Users can safely book available slots.

Backend Validations: The system actively prevents duplicate bookings, overbooking beyond maximum capacity, or booking closed treks.
Personal History: Users have a dedicated dashboard to view past trekking logs and current booking statuses.

# Project Structure
app.py: The application factory that initializes Flask, connects the database, registers Blueprints, and injects the Admin user.
models.py: Contains the SQLAlchemy Python classes representing the normalized schema (Users, Treks, Slots, Bookings).
routes/: Contains the separated backend controllers mapped via Blueprints (auth.py, admin.py, staff.py, user.py).
templates/: Contains the Jinja2 HTML files, organized by roles (admin/, staff/, user/) and shares a global base.html for navigation.
static/: Contains images.

# Installation and Setup
1. Create a Python Virtual Environment
Create an isolated environment to prevent package conflicts.

~ Bash
python -m venv venv

2. Activate the Virtual Environment

Windows (PowerShell):
.\venv\Scripts\Activate.ps1

3. Install Dependencies
Install Flask and Flask-SQLAlchemy.

~ Bash
pip install Flask Flask-SQLAlchemy

4. Initialize the Database and Start the Server
Run the core application file. This step programmatically generates the trekking.db SQLite database file and seeds the primary Admin account.

~ Bash
python app.py

5. Access the Portal
Open your web browser and navigate to the local development server:

~ http://127.0.0.1:5000