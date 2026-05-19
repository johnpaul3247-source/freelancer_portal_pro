Freelancer Hiring Portal

A modern Django-based Freelancer Hiring Portal designed to connect clients and freelancers through a professional bidding and hiring platform. The system enables clients to post projects, freelancers to submit bids, manage payments, track project progress, and build professional profiles in a clean and user-friendly environment.

🌐 Platform Overview
👤 Client Dashboard
Post freelance projects
Manage project applications
Hire freelancers
Track project status
Manage payments and reviews
💼 Freelancer Dashboard
Create professional profile
Browse available projects
Submit bids
Track hired projects
Manage portfolio and reviews
🛠️ Admin Dashboard
Manage users
Monitor projects and bids
Handle payments
Manage reviews and reports
✨ Features
🔐 Authentication System
User Registration
Login & Logout
Role Selection (Client / Freelancer)
Secure Authentication
👨‍💻 Freelancer Module
Freelancer profile creation
Skills & experience management
Portfolio upload
Project bidding system
Bid tracking
Work submission
🧑‍💼 Client Module
Post projects/jobs
Set project budget
Review freelancer bids
Hire freelancers
Project management dashboard
💰 Payment Module
Payment tracking
Project payment management
Payment status updates
⭐ Review & Rating System
Freelancer ratings
Client feedback system
Review management
📂 Project Management
Active project tracking
Completed project records
Work submission handling
🧰 Tech Stack
Layer	Technology
Backend	Python, Django
Frontend	HTML5, CSS3, Bootstrap
Database	SQLite3
Authentication	Django Authentication
Version Control	Git & GitHub
⚙️ Installation & Setup
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/freelancer-portal-pro.git
cd freelancer-portal-pro
2. Create virtual environment
Windows
python -m venv venv
venv\Scripts\activate
Mac/Linux
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Run migrations
python manage.py makemigrations
python manage.py migrate
5. Create admin user
python manage.py createsuperuser
6. Run the server
python manage.py runserver
7. Open browser
http://127.0.0.1:8000/
📁 Project Structure
freelancer_portal_pro/
│
├── accounts/
├── bidding/
├── jobs/
├── payments/
├── reviews/
├── templates/
├── media/
├── freelancer_portal/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
