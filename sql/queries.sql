--Retrieve jobs based on status.
select * from jobs where Status = 'Pending';

--Retrieve the latest submitted jobs.
select * from jobs order by Created_At desc, id desc limit 5;

--Count jobs based on their status.
select status, count(*) as job_count from jobs group by Status;
