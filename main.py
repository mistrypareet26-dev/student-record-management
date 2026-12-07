from student_manager import *

def main():
    students = load_data()

    while True:
        print('\n1. Add \n2. View  \n3. Search  \n4. Update \n5. Delete  \n6. Exit')
        choice = input('Enter choice the No.(1-6): ').strip()

        if choice == '1':
            add_students(students)
        elif choice == '2':
            view_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            update_student(students)
        elif choice == '5':
            delete_student(students)
        elif choice == '6':
            print('Goodbye!')
            break
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    main()