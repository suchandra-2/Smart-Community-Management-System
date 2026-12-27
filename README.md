# Smart Community Management System

A web-based community collection and financial management application developed using **Python and Django**. The system helps housing societies manage resident payments, collection records, receipts, expenses, and financial summaries through a centralized dashboard.

## Project Overview

The Smart Community Management System is designed to simplify the management of housing society funds. It provides a centralized platform where residents can submit payment details and committee members can review payments, manage financial records, and monitor collections.

The project also includes a basic Machine Learning model to estimate the next month's collection using historical sample data.

## Key Features

- **Member Management:** Maintain resident details, flat numbers, and collection dues.
- **Payment Submission:** Submit payment details with transaction ID and payment date.
- **Payment Verification:** Committee members can review and update payment statuses.
- **Partial Payment Support:** Track payments that cover only part of a member's dues.
- **Receipt Generation:** Generate payment receipts after payment approval.
- **Committee Dashboard:** View members, collections, pending dues, and financial summaries.
- **Expense Management:** Maintain society expense records.
- **AI Collection Prediction:** Estimate the next month's collection using Linear Regression.
- **Admin Panel:** Manage application records through Django Admin.
- **Access Protection:** Restrict committee dashboard access to authorized staff.

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Django
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Machine Learning:** Scikit-learn, NumPy
- **Visualization:** Chart.js
- **Development Tools:** VS Code, Git, GitHub

## AI-Based Collection Prediction

The project uses a basic **Linear Regression** model from Scikit-learn to predict the next month's collection.

The current prototype uses five historical sample collection values:

| Month | Collection |
|---|---:|
| Month 1 | ₹500 |
| Month 2 | ₹1,200 |
| Month 3 | ₹1,800 |
| Month 4 | ₹2,600 |
| Month 5 | ₹3,500 |

**Predicted collection for Month 6: ₹4,140**

The prediction is displayed on the dashboard along with a historical collection chart.

*Note: The current model uses sample data for demonstration. It is not yet trained automatically using live database transactions.*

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

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

## Important Application Pages

- **Home Page:** `/`
- **Payment Portal:** `/payment/`
- **Committee Dashboard:** `/committee-dashboard/`
- **Admin Panel:** `/admin/`

## Project Screenshots

### Home Page

![Home Page](screenshots/home.png)

### Payment Portal

![Payment Portal](screenshots/payment-top.png)

![Payment Form](screenshots/payment-form.png)

### Committee Dashboard

![Committee Dashboard](screenshots/dashboard.png)

![Dashboard Details](screenshots/dashboard-details.png)

### Payment Receipts

![Payment Receipt](screenshots/receipt-1.png)

![Payment Receipt Details](screenshots/receipt-2.png)

## Future Scope

- PostgreSQL database integration.
- Online deployment and cloud hosting.
- Integration with a secure payment gateway.
- Dynamic collection prediction using actual historical database records.
- Advanced financial reports and analytics.
- Further improvements to the user interface and reporting features.

## Project Status

Core application features and the initial AI prediction module have been implemented. Deployment and further enhancements are planned.

## Developer

**Suchandra**

GitHub: https://github.com/suchandra-2