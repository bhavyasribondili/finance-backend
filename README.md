# Finance Data Processing and Access Control Backend

## Overview

This project is a backend system for a finance dashboard that manages financial records, user roles, access permissions, and summary analytics. The application demonstrates backend architecture, API design, role based access control, data validation, and dashboard aggregation logic.

The system supports multiple user roles with different permissions and provides endpoints for managing financial data along with summary insights for dashboards.

## Tech Stack

FastAPI
Python
SQLAlchemy
SQLite
Pydantic
Uvicorn

## Live Deployment

API Documentation
https://finance-backend-3ul3.onrender.com/docs

GitHub Repository
https://github.com/bhavyasribondili/finance-backend

## Features

### User and Role Management

Create users with roles
Assign roles such as Viewer, Analyst, and Admin
Manage active and inactive users
Restrict actions based on roles

### Financial Records Management

Create financial records
View financial records
Update records
Delete records
Filter records by type, category, and date
Search records by note
Sorting by date and amount
Pagination support

### Dashboard Summary APIs

Total income calculation
Total expense calculation
Net balance calculation
Category wise totals
Recent transactions
Monthly trends
Top categories

### Access Control

Viewer can only view dashboard and records
Analyst can view records and analytics
Admin can create, update, and delete records
Role based access enforced at backend level

### Validation and Error Handling

Request body validation using Pydantic
Proper HTTP status codes
Handling invalid inputs
Handling missing records
Access restriction errors

### Data Persistence

SQLite database used for storing users and financial records
SQLAlchemy ORM for database interactions

## API Endpoints

### Users

GET /users/
Retrieve all users

POST /users/
Create a new user

### Records

POST /records/
Create financial record

GET /records/
Retrieve records with filtering and pagination

PUT /records/{record_id}
Update financial record

DELETE /records/{record_id}
Delete financial record

### Dashboard

GET /dashboard/summary
Get total income, expense, and balance

GET /dashboard/category
Get category wise totals

GET /dashboard/recent
Get recent transactions

GET /dashboard/monthly
Get monthly summary

GET /dashboard/top-categories
Get top categories

## Access Control Logic

Admin
Full access to create, update, delete records and manage users

Analyst
Read only access to records and dashboard analytics

Viewer
Read only access to dashboard and records

Authentication is implemented using a mock header based approach where user role is determined using the user-id header.

## Project Structure

finance-backend
main.py
database.py
models.py
schemas.py
requirements.txt
routes
users.py
records.py
dashboard.py
utils
role_checker.py

## Installation and Setup

Clone the repository
git clone https://github.com/bhavyasribondili/finance-backend.git

Navigate to project directory
cd finance-backend

Create virtual environment
python -m venv venv

Activate virtual environment
venv\Scripts\activate

Install dependencies
pip install -r requirements.txt

Run the application
uvicorn main:app --reload

Open API documentation
http://127.0.0.1:8000/docs

## Assumptions

Authentication implemented using header based mock user system
SQLite used for simplicity
Roles are predefined as Viewer, Analyst, and Admin
Focus is on backend logic and API design

## Optional Enhancements Implemented

Pagination for record listing
Filtering and search functionality
Sorting support
Role based access control middleware
Swagger API documentation
Dashboard analytics endpoints

## Evaluation Criteria Coverage

Backend design with modular structure
Role based access control
CRUD operations for financial records
Dashboard aggregation logic
Database persistence using SQLite
Validation and error handling
Clear API documentation
Clean and maintainable code structure

## Conclusion

This project demonstrates a well structured backend system for financial data management with role based access control and dashboard analytics. The implementation focuses on clarity, correctness, and maintainability while covering all core requirements of the assignment.
