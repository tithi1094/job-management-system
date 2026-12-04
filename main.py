from fastapi import FastAPI, HTTPException
from database import db_connection
from data_models import CreateJob, StatusUpdate
import logging
import psycopg

app = FastAPI(title="Job Management System")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# GET -> /jobs Retrieve all jobs and jobs by names
@app.get("/jobs")
def get_jobs(name: str | None = None):
    try:
        with db_connection() as connection:
            with connection.cursor() as cursor:
                if name is None:
                    cursor.execute("select * from jobs order by ID")
                else:
                    cursor.execute("select * from jobs where Name ILIKE %s order by ID",  (f"%{name}%",))
                jobs = cursor.fetchall()
        logger.info("Retrieved %s jobs", len(jobs))
        return jobs

    except psycopg.OperationalError:
        logger.exception("Database connection failed")
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )

    except psycopg.Error:
        logger.exception("Failed to retrieve jobs")
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve jobs"
        )

# POST -> /jobs Create a new jobs
@app.post("/jobs", status_code=201)
def create_jobs(job: CreateJob):
    try:
        with db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """insert into jobs(name, description, priority, status)
                    values (%s, %s, %s, %s)
                    RETURNING *""",
                    (job.name, job.description, job.priority, job.status)
                )
                new_job = cursor.fetchone()

        logger.info("Created job with ID %s", new_job["id"])
        return new_job

    except psycopg.OperationalError:
        logger.exception("Database connection failed")
        raise HTTPException(status_code=503, detail="Database unavailable")

    except psycopg.Error:
        logger.exception("Failed to create job")
        raise HTTPException(status_code=500, detail="Failed to create job")

# GET -> Retrieves the details of an individual job using its ID
@app.get("/jobs/{id}")
def get_jobs_by_id(id: int):
    if id <= 0:
        raise HTTPException(status_code=400, detail="Invalid job ID")

    try:
        with db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "select * from jobs where id = %s", (id,)
                )
                job = cursor.fetchone()
        if job is None:
            raise HTTPException(status_code=404, detail="Job not found")
        logger.info("Retrieved job with ID: %s", id)
        return job

    except psycopg.OperationalError:
        logger.exception("Database connection failed")
        raise HTTPException(status_code=503, detail="Database unavailable")

    except psycopg.Error:
        logger.exception("Failed to retrieve job")
        raise HTTPException(status_code=500, detail="Failed to retrieve job")

# PATCH -> Update job status
@app.patch("/jobs/{id}/status")
def update_job_status(id: int, job: StatusUpdate):
    if id <= 0:
        raise HTTPException(status_code=400, detail="Invalid job ID")

    try:
        with db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE jobs SET status = %s WHERE id = %s returning *",
                    (job.status, id)
                )
                updated_job = cursor.fetchone()

        if updated_job is None:
            raise HTTPException(status_code=404, detail="Job not found")

        logger.info("Updated job %s to %s", id, job.status)
        return updated_job

    except psycopg.OperationalError:
        logger.exception("Database connection failed")
        raise HTTPException(status_code=503, detail="Database unavailable")

    except psycopg.Error:
        logger.exception("Failed to update job status")
        raise HTTPException(status_code=500, detail="Failed to update job status")

# DELETE -> Delete a job by ID
@app.delete("/jobs/{id}")
def delete_job(id: int):
    if id <= 0:
        raise HTTPException(status_code=400, detail="Invalid job ID")

    try:
        with db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "delete from jobs where id = %s returning id", (id,)
                )
                deleted_job = cursor.fetchone()

        if deleted_job is None:
            raise HTTPException(status_code=404, detail="Job not found")

        logger.info("Deleted job with ID %s", id)

        return {
            "message": "Job deleted successfully",
            "id": id
        }

    except psycopg.OperationalError:
        logger.exception("Database connection failed")
        raise HTTPException(status_code=503, detail="Database unavailable")

    except psycopg.Error:
        logger.exception("Failed to delete job")
        raise HTTPException(status_code=500, detail="Failed to delete job")