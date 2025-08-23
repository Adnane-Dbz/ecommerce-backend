# 🛒 Simple E-commerce Backend

A simple backend for an e-commerce application.  
This project provides a **REST API** for managing **users, products, and shopping cart**.  
Built with **Django** and **Django REST Framework (DRF)**.

---

## 🚀 Features
- User registration and authentication  
- Product management (list, detail, add, update, delete)  
- Shopping cart management (add/remove products, view cart)  
- REST API ready to connect with any frontend (React, Flutter, Angular, etc.)

---

## ⚙️ Installation

### 1️⃣ Clone the repository

git clone https://github.com/Adnane-Dbz/ecommerce-backend.git
cd ecommerce-backend

2️⃣ Create a virtual environment

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3️⃣ Install dependencies

pip install -r requirements.txt

4️⃣ Apply migrations

python manage.py migrate

5️⃣ Create a superuser

python manage.py createsuperuser

6️⃣ Run the development server

python manage.py runserver

👉 API available at: http://127.0.0.1:8000/



## 📊 Database Model (MCD)

Here is the conceptual data model used in this project:


<p align="center">
  <img src="doc/mcd.jpg" alt="MCD" width="600"/>
</p>

## 📊 use case diagram

<p align="center">
  <img src="doc/use_case.png" alt="u" width="600"/>
</p>

