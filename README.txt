JOB MANAGEMENT SYSTEM

1. OVERVIEW:
This project is a basic Job Management System developed using Python, FastAPI and PostgreSQL. 
It provides REST APIs to create, retrieve, search, update and delete jobs.
The sample jobs are based on storage infrastructure operations, inspired by my previous 
experience working with distributed storage systems at AWS.

2. TECHNOLOGIES USED:
    a. Python 3.12.11
    b. FastAPI
    c. PostgreSQL 17.4
    d. Psycopg
    e. Pydantic
    f. Uvicorn
    g. pgAdmin 4
    h. Swagger UI

3. PROJECT STRUCTURE:
job-management-system/
    > screenshots/
    > sql/
        > create_table.sql
        > insert_data.sql
        > queries.sql
    > .env.example
    > .gitignore
    > data_models.py
    > database.py
    > main.py
    > README.txt
    > requirements.txt

insert_data.sql - Eight sample job records inserted.
queries.sql - SQL queries to retrieve jobs by status, fetch recently submitted jobs 
                and calculate the number of jobs in each status.
main.py - REST API implementation, logging and exception handling.
database.py - PostgreSQL database connection.
data_models.py - Validates the data received from API requests.
create_table.sql - Table creation and database constraints.
.gitignore - Excludes local configuration and unnecessary files.
screenshots - Testing screenshots.
Requirements.txt - Required Python dependencies.

4. DATABASE DESIGN:

Database name: job_management
Table name: jobs

id: Auto-generated primary key.
name: Job name.
description: Job description.
priority: Low, Medium or High.
status: Pending, Processing, Completed or Failed.
created_at: Job creation timestamp.

Database constraints are implemented to maintain data integrity.

5. API ENDPOINTS

GET /jobs -> Retrieve all jobs.
GET /jobs?name=Volume -> Search jobs by name.
POST /jobs -> Create a new job.
GET /jobs/{id} -> Retrieve job details by ID.
PATCH /jobs/{id}/status -> Update job status.
DELETE /jobs/{id} -> Delete a job.

6. SETUP:

Prerequisites:
- Python 3.12
- PostgreSQL
- Git

    a. Clone the repository and navigate to the project directory.
    b. Create and activate a Python virtual environment:
        conda create -n job-management python=3.12
        conda activate job-management
    c. Install the dependencies:
        python -m pip install -r requirements.txt
    d. Create a PostgreSQL database named job_management.
    e. Execute Execute the following SQL scripts in the exact order:
        sql/create_table.sql
        sql/insert_data.sql
    f. Create a .env file with the following database configuration:
        DB_HOST=localhost
        DB_PORT=5432
        DB_NAME=job_management
        DB_USER=your_username
        DB_PASSWORD=your_password
    g. Update the database configuration according to your local setup. I used port 5434 in my development environment.
    h. Start the application:
        python -m uvicorn main:app --reload
    i. Open Swagger UI for API testing:
        http://127.0.0.1:8000/docs

7. WORKING MECHANISM:
When a user sends an API request, FastAPI receives the request and validates the input using the models 
defined in data_models.py.
Once the input is validated, the application establishes a connection with PostgreSQL using the db_connection() 
function in database.py. Based on the requested operation, the application executes the appropriate SQL query 
to retrieve, insert, update or delete job records. Then parameterized queries are used to prevent SQL injection. 
Database transactions are automatically committed on success or rolled back in case of any error, and connections 
are closed after each operation.
Then the application returns the result in JSON format along with an appropriate HTTP status code.
Logging is implemented to track application activities, while exception handling manages invalid requests, 
missing records and database failures.

8. ERROR HANDLING:

200 - Successful operation.
201 - Job created successfully.
400 - Invalid job ID.
404 - Job not found.
422 - Input validation failed.
500 - Database operation failed.
503 - Database unavailable.

9. API TESTING:
The APIs were tested using Swagger UI for successful operations, invalid inputs, nonexistent job IDs, 
status updates and deletion.
The API testing screenshots are available in the screenshots folder.