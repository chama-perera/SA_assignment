# Mian file 

from src.business_logic.models import Student, student
from src.data import DataStore
from src.data.repositories import StudentRepository

def test_Enrolment():
    print("Enrollment system is running")
     #create a DataStore
    data_store = DataStore()

    #create a student
    chamath = Student(student_id="S001", name="Chamath", email="chamath@gmail.com", phone="0777777777")

    # create a student repository
    student_repository = StudentRepository(data_store)
    #save the student to the data store
    student_repository.save(chamath)
    #get the student from the data store
    print(student_repository.find_all())
    print(data_store.get_system_stats())

    student_repository.delete("S001")
    print("After delete")
    print(data_store.get_system_stats())
    print(student_repository.find_all())

# Call the function to run it
if __name__ == "__main__":
    test_Enrolment()