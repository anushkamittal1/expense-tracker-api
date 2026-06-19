# Expense Tracker

A full-stack expense tracking application built to manage personal finances through a simple dashboard, transaction management system, and financial analytics.

The project provides secure user authentication, transaction CRUD operations, real-time financial summaries, and expense visualization using a FastAPI backend and a React frontend.

## Features

### Authentication

* User registration and login
* JWT-based authentication
* Protected routes and secured API access

### Transaction Management

* Add new transactions
* Edit existing transactions
* Delete transactions
* View transaction history
* Search transactions by category
* Filter transactions by income and expense

### Dashboard & Analytics

* Total income overview
* Total expense overview
* Net balance calculation
* Daily expense trend visualization
* Monthly financial summaries
* Real-time dashboard updates

---

## Tech Stack

### Backend

* FastAPI
* SQLAlchemy
* PostgreSQL
* Pydantic
* JWT Authentication

### Frontend

* React
* React Router
* Axios
* Tailwind CSS
* Recharts

---

## Project Structure

```bash
expense_tracker/
│
├── app/
│   ├── routes/
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── main.py
│
├── expense-tracker-ui/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.jsx
│
└── README.md
```

---

## Key Learnings

While building this project, I worked on:

* Designing REST APIs using FastAPI
* Database modeling with SQLAlchemy ORM
* JWT-based authentication and authorization
* Integrating React frontend with backend APIs
* State management and API handling using Axios
* Building responsive dashboards using Tailwind CSS
* Implementing complete CRUD functionality

---

## Running the Project

### Backend

```bash
cd expense_tracker

pip install -r requirements.txt

uvicorn app.main:app --reload
```

### Frontend

```bash
cd expense-tracker-ui

npm install

npm run dev
```

---

## Future Improvements

* User-specific transaction ownership
* Budget planning and spending limits
* Category-wise analytics
* Export transactions as CSV/PDF
* Dark mode support
* Advanced reporting and insights

---

Built as a learning project to explore full-stack development with FastAPI and React.
