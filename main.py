from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
stu=[]

class students(BaseModel):
    name: str
    enrollment: int
    course: str
    # id_deleted : 

# to add or create data
@app.post("/students/")
def create_student(student: students):
    stu.append(student.dict())
    return{
        "msg":"student added successfully",
        "data": stu 
    } 
# to get all data
@app.get("/getstudents/")
def get_student():
    return{
        "msg":"student added successfully",
        "data": stu
    }

# this is use for get data by id
@app.get("/getstudentbyid/{enrollment}")
def get_student_by_id(enrollment: int):
    for student in stu:
        if student["enrollment"] == enrollment:
            return{
                "msg": "student data retrieved successfull",
                "data": student
            }
    return{
        "msg":"student not found"
    }

# to update student by id
@app.put("/putstudent/{enrollment}")
def update_student(enrollment: int, up_student: students):
    for i in stu:
        if i["enrollment"] == enrollment:
            i["name"] = up_student.name
            i["enrollment"] = up_student.enrollment
            i["course"] = up_student.course
            return{
                "msg":"student data updated successfully",
                "data":i
            }
    return{
        "msg": "student not found"
    }

# delet all data
# @app.delete("/deletestudent/")
# def delete_student(enrollment: int):
#     for i in stu:
#         if i["enrollment"] == enrollment:
            


# delete by id
@app.delete("/deletestudent/{enrollment}")
def delete_by_id(enrollment: int):
    for i in stu:
        if i["enrollment"] == enrollment:
            stu.remove(i)
            return{
                "msg":"student delete successfully",
                "data": stu
            }
    return{
        "msg":"student not found"
    }
            
            

