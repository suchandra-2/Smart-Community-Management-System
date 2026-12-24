# Smart Community Management System

A web-based community management application developed using Python and Django to help manage community collections, payments, receipts, and financial records.

## Project Overview

The Smart Community Management System aims to simplify the process of managing community funds through a centralized web application. It provides a dashboard to monitor collections and helps maintain payment records.

## Features

- Community collection management
- Payment submission and tracking
- Payment receipt management
- Committee dashboard
- Expense management foundation
- AI-based collection prediction using Linear Regression
- Django Admin Panel

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Machine Learning:** Scikit-learn, NumPy
- **Tools:** VS Code, Git, GitHub

## AI-Based Collection Prediction

The project includes a basic machine learning model using Linear Regression to predict future community collections based on historical collection data.

## Project Setup

### 1. Clone the repository

```bash
git clone https://github.com/suchandra-2/Smart-Community-Management-System.git
```

### 2. Open the project folder

```bash
cd Smart-Community-Management-System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/

## Future Improvements

- Resident and flat management
- User authentication and role-based access
- Improved payment history and outstanding balance tracking
- Financial reports and analytics
- Responsive user interface
- PostgreSQL database integration
- Cloud deployment

## Project Status

Currently under development.

## Developer

**Suchandra**

GitHub: https://github.com/suchandra-2
## Project Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Payment Portal
![Payment Portal](screenshots/payment-top.png)

![Payment Form](screenshots/payment-form.png)

### Committee Dashboard
![Committee Dashboard](screenshots/dashboard.png)

![Dashboard Details](screenshots/dashboard-details.png)

### Payment Receipt
![Payment Receipt](screenshots/receipt-1.png)

![Payment Receipt Details](screenshots/receipt-2.png)