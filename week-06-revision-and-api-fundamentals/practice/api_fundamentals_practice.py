import json

# Sample data representing API resources
departments = [
    {
        "id": 1,
        "name": "Computer Science",
        "description": "Computing and programming"
    },
    {
        "id": 2,
        "name": "Software Engineering",
        "description": "Software development"
    }
]


# GET: Retrieve all departments
def get_departments():
    return {
        "status": 200,
        "data": departments
    }


# GET: Retrieve one department
def get_department(department_id):
    for department in departments:
        if department["id"] == department_id:
            return {
                "status": 200,
                "data": department
            }

    return {
        "status": 404,
        "message": "Department not found"
    }


# POST: Create a department
def create_department(name, description):
    if not name.strip():
        return {
            "status": 400,
            "message": "Department name is required"
        }

    new_department = {
        "id": max(d["id"] for d in departments) + 1,
        "name": name,
        "description": description
    }

    departments.append(new_department)

    return {
        "status": 201,
        "data": new_department
    }


# Display API-style responses
print("GET ALL DEPARTMENTS")
print(json.dumps(get_departments(), indent=4))

print("\nGET DEPARTMENT WITH ID 1")
print(json.dumps(get_department(1), indent=4))

print("\nCREATE NEW DEPARTMENT")
print(json.dumps(
    create_department(
        "Artificial Intelligence",
        "AI and machine learning"
    ),
    indent=4
))

print("\nGET NON-EXISTENT DEPARTMENT")
print(json.dumps(get_department(99), indent=4))
