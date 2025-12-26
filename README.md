# Employee Management System (Django)

A simple Employee Management System built using **Django (Python)** where users can log in and perform **CRUD (Create, Read, Update, Delete)** operations on employee records.  
This project uses **Django’s built-in authentication** and **function-based views**.  

---

## 🚀 Features

- Secure Login & Logout using Django Authentication
- Add New Employees
- View Employee List
- Update Employee Records
- Delete Employee Records
- Pages Protected — Login Required to Access

---

## Screenshots

### Register / Sign Up  
![Sign Up](screenshots/sign_up.png)

---

### Sign In  
![Sign In](screenshots/sign_in.png)

---

### Add Employee Page
![Add Employee 1](screenshots/add_emp_part1.png)  
![Add Employee 2](screenshots/add_emp_part2.png)

---

### Employee List  
![Employee List](screenshots/display_emp.png)

---

### Update Employee Page
![Update Employee 1](screenshots/update_emp_part1.png)  
![Update Employee 2](screenshots/update_emp_part2.png)

---

### Delete Employee Page
![Delete Employee](screenshots/delete_emp.png)

---

## Quick Start

1. Clone the repo:
```bash
git clone https://github.com/omkarpawar2002/Employee_Management.git
cd Employee_Management
```

2.Create & activate a virtual environment:
```
python -m venv venv
venv\scripts\activate
```

3.Install dependencies:
```
pip install -r requirements.txt
```

4.Apply migrations
```
python manage.py migrate
```

5.Run the development server:
```
python manage.py runserver
```

## 🌱 Future Improvements

- 🔍 **Search & Pagination** for large employee lists  
- 🎨 **UI Enhancement** using Bootstrap or Tailwind CSS  
- 👥 **Role-Based Access Control (RBAC)** for Admin & Staff  
- 🔗 **REST API Integration** using Django REST Framework (DRF)
