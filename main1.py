jobs = [
    {"id": 1, "title": "Python Developer", "company": "Google", "salary": 50000},
    {"id": 2, "title": "Web Developer", "company": "Microsoft", "salary": 40000},
    {"id": 3, "title": "Data Analyst", "company": "Amazon", "salary": 60000},
    {"id": 4, "title": "Java Developer", "company": "Infosys", "salary": 35000}
]

print("===== JOB BOARD PLATFORM =====")

print("\nAll Available Jobs:")

for job in jobs:
    print(job)

print("\nJobs with salary above 40000:")

filtered_jobs = list(filter(lambda job: job["salary"] > 40000, jobs))

for job in filtered_jobs:
    print(job)

print("\nPython Developer Jobs:")

python_jobs = [
    job for job in jobs
    if "Python" in job["title"]
]

for job in python_jobs:
    print(job)