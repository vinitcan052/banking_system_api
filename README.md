# 🏦 Banking System API (FastAPI + MySQL)

A backend banking system built using FastAPI that supports account management and secure financial transactions such as deposits, withdrawals, and transfers.

---

## 🚀 Features

* User account creation
* Multiple bank accounts per user (max limit enforced)
* Deposit funds
* Withdraw funds with balance validation
* Transfer money between accounts
* Transaction history tracking
* Password hashing using bcrypt
* Database transaction safety (commit/rollback)

---

## 🧠 Key Concepts Implemented

* RESTful API design using FastAPI
* SQLAlchemy ORM for database operations
* ACID-compliant transaction handling
* Error handling using HTTPException
* Business logic constraints (account limits, balance checks)

---

## 🏗️ Tech Stack

* **Backend:** FastAPI (Python)
* **Database:** MySQL
* **ORM:** SQLAlchemy
* **Authentication (basic):** bcrypt password hashing

---

## 📁 Project Structure

```
app/
 ├── main.py
 ├── database.py
 ├── models.py
 ├── schemas.py
 ├── routers/
 │    ├── users.py
 │    ├── accounts.py
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/banking-system.git
cd banking-system
```

---

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Database

Update your database connection string in `database.py`:

```
mysql+mysqlconnector://username:password@localhost:3306/database_name
```

Make sure MySQL is running.

---

### 5. Run the server

```bash
uvicorn app.main:app --reload
```

---

### 6. Access API docs

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## 🔄 API Endpoints (Summary)

### Users

* `POST /users/signup`
* `POST /users/login`

### Accounts

* `POST /accounts/` → Create account
* `GET /accounts/user/{user_id}` → Get all user accounts
* `GET /accounts/{account_id}` → Get account details

### Transactions

* `POST /accounts/deposit`
* `POST /accounts/withdraw`
* `POST /accounts/transfer`
* `GET /accounts/transactions/{account_id}`

---

## ⚠️ Limitations (Known)

* No JWT authentication (can be added later)
* Account limit enforcement is application-level (not fully concurrency-safe)
* No rate limiting or logging

---

## 🚀 Future Improvements

* JWT-based authentication & protected routes
* Database-level constraints for stronger consistency
* Logging & monitoring
* Docker deployment

---

## 💡 What I Learned

* Designing backend systems with real-world constraints
* Handling financial transactions safely using DB transactions
* Structuring scalable APIs with FastAPI
* Debugging and improving data consistency

---

## 👨‍💻 Author

Built as part of backend development learning and project portfolio.
