import json, os

FILE_NAME = 'students.json'

def load_data():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME,'r') as f:
            return json.load(f)
        
    except json.JSONDecodeError:
        print('Data file is corrupted. Starting with an empty list.')
        return []



def save_data(students):
    with open(FILE_NAME,'w') as f:
        json.dump(students, f, indent = 4)
        
        

def data_validate(id,name,age,marks):
  
  if id <= 0:
    print('ID must be a positive number')
    return False
            
  if not 0 <= marks <= 100:
    print('Enter a valid marks')
    return False
            
  if not 0 <= age <= 100:
    print('Enter a valid age')
    return False
            
  if not name.strip():
    print('Name is empty!')
    return False
  
  return True     





def find_student(students,id):
  for student in students:
    if student['id'] == id:
      return student
  return None
    
    

def add_students(students):
    try:
        id = int(input('Enter your student id:'))
        name = input('Enter your name:')
        age = int(input('Enter your age:'))
        marks = float(input('Enter your marks:'))
  
    except ValueError:
        print('Enter a valid value')
        return

    for student in students:
            if student['id'] == id:
                print(f'{id} already exists!')
                return
                
    if not data_validate(id,name,age,marks):
        return
  
    student = {'id': id, 'name': name, 'age': age, 'marks': marks}
  
    students.append(student)
  
    save_data(students)
  
  
    print('Student added successfully!')
    

    
   
def view_students(students):
  if not students:
        print('No records found.')
        return
  for s in students:
        print(f'id : {s['id']},name : {s['name']}, age : {s['age']}, marks : {s['marks']}')    
        




def search_student(students):
  try:
    id = int(input('Enter id to search:'))
  except ValueError:
    print('id is not valid')
    return

  student = find_student(students,id)

  if student is None:
    print('student Not found')
    return
  else:
    print(f'id : {student['id']},name : {student['name']}, age : {student['age']}, marks : {student['marks']}')
    




def update_student(students):
  try:
    id = int(input('Enter student id to be updated:'))
  except ValueError:
    print('id is not valid')
    return

  student = find_student(students,id)

  if student is None:
    print('id does not exist')
    return

  
  field = input('Enter the field to be changed:').strip().lower()
  if field == 'name':
    new_name = input('Enter the name to be updated:').strip()
    if not new_name:
      print('name is empty')
      return
        
    student['name'] = new_name

  elif field == 'age':
    try:
      new_age = int(input('Enter the age to be updated:'))
    except ValueError:
      print('Enter a valid value')
      return

    if not 0 <= new_age <= 100:
      print('Enter a valid age.')
      return
    student['age'] = new_age
      

  elif field == 'marks':
    try:
      new_marks = float(input('Enter the new marks: '))
    except ValueError:
      print('Enter a valid value.')
      return
    if not 0 <= new_marks <= 100:
      print('Enter a valid marks.')
      return
    student['marks'] = new_marks 

    
  else:
    print('Invalid field. choose name/age/marks')
    return
      
  save_data(students)
  print('Data updated successfully!')


def delete_student(students):
  try:
    id = int(input('Enter the id to be deleted:'))
  except ValueError:
    print('Enter a valid id')
    return
  

  student = find_student(students,id)

  if student is None:
    print('id does not exist')
    return

  confirm = input(f"Delete {student['name']}? (y/n): ").strip().lower()
  if confirm != 'y':
    print('Delete cancelled.')
    return

  students.remove(student) 

  save_data(students)
  print('Data deleted successfully!')
