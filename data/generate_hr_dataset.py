import random
import pandas as pd
from faker import Faker

fake = Faker()

departments = [
    "Human Resources",
    "Finance",
    "IT",
    "Sales",
    "Marketing",
    "Operations",
    "Customer Support"
]

job_roles = [
    "Manager",
    "Analyst",
    "Engineer",
    "Specialist",
    "Coordinator",
    "Assistant",
    "Consultant"
]

education = [
    "High School",
    "Bachelor",
    "Master",
    "PhD"
]

cities = [
    "Casablanca",
    "Rabat",
    "Marrakech",
    "Tangier",
    "Agadir",
    "Fes",
    "Oujda"
]

rows = []

for employee_id in range(1, 1001):

    salary = random.randint(5000, 30000)

    experience = random.randint(0, 20)

    performance = random.randint(1, 5)

    rows.append({

        "EmployeeID": employee_id,

        "FirstName": fake.first_name(),

        "LastName": fake.last_name(),

        "Gender": random.choice(["Male", "Female"]),

        "Age": random.randint(22, 60),

        "Department": random.choice(departments),

        "JobRole": random.choice(job_roles),

        "Education": random.choice(education),

        "Experience": experience,

        "Salary": salary,

        "PerformanceScore": performance,

        "YearsAtCompany": random.randint(0, 15),

        "HireDate": fake.date_between(
            start_date="-15y",
            end_date="today"
        ),

        "Attrition": random.choice(["Yes", "No"]),

        "Overtime": random.choice(["Yes", "No"]),

        "City": random.choice(cities),

        "Country": "Morocco",

        "Manager": fake.name()

    })

df = pd.DataFrame(rows)

df.to_csv("hr_data.csv", index=False)

print("Dataset created successfully!")