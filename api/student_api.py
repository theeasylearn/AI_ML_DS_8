from fastapi import FastAPI

#create list (JSON)
data = [
    {'id': 1, 'name': 'Ajay', 'age': 16, 'weight': 55.22},
    {'id': 2, 'name': 'Vijay', 'age': 17, 'weight': 62.50},
    {'id': 3, 'name': 'Priya', 'age': 18, 'weight': 52.75},
    {'id': 4, 'name': 'Rahul', 'age': 19, 'weight': 68.40},
    {'id': 5, 'name': 'Neha', 'age': 20, 'weight': 48.60},
    {'id': 6, 'name': 'Karan', 'age': 21, 'weight': 75.30},
    {'id': 7, 'name': 'Pooja', 'age': 22, 'weight': 55.80},
    {'id': 8, 'name': 'Amit', 'age': 23, 'weight': 62.45},
    {'id': 9, 'name': 'Riya', 'age': 24, 'weight': 50.20},
    {'id': 10, 'name': 'Meet', 'age': 25, 'weight': 70.65},
    {'id': 11, 'name': 'Krishna', 'age': 26, 'weight': 73.80},
    {'id': 12, 'name': 'Diya', 'age': 27, 'weight': 59.25}
]
app = FastAPI()

@app.get("/students")
def getStudent():
    return data 

@app.get("/students/{student_id}")
def getStudent(student_id: int):
    temp = []
    for row in data:
        if row['id'] == student_id:
            temp.append(row)
            break
    if len(temp) == 0:
        return {'message':'student not found'}
    else:
        return temp 

@app.post("/students")
def insertStudent(student_id:int,name:str,age:int,weight:float):
    student = {'id': student_id, 'name': name, 'age': age, 'weight': weight}
    data.append(student)
    return {'message':'student added'}

@app.put("/students")
def updateStudent(student_id:int,name:str,age:int,weight:float):
    isStudentFound = False
    for student in data:
        if student['id'] == student_id:
            isStudentFound = True 
            #update student name, age and weight
            student['name'] = name
            student['age'] = age 
            student['weight']  = weight 
            break #stop loop
    if isStudentFound == True:
        return {'message':'student detail updated successfully'}
    else:
        return {'message':'student not found'}

@app.delete("/students")
def deleteStudent(student_id: int = 0):
    if student_id == 0:
        return {'message':'student id is required input'}
    position = -1
    for index,student in enumerate(data):
        if student['id'] == student_id:
            position = index 
            break 
    if position != -1:
        del data[position]
        return {'message':'student deleted successfully'}
    else:
        return {'message':'student not found'}