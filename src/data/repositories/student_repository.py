"""
Student repository for data access operations.
Handles all student-related data storage and retrieval.
"""

from typing import List, Optional, Dict
from ...business_logic.models.student import Student

class StudentRepository:
    
    def __init__(self, data_store):
        self.data_store = data_store 
    
    # here we save student object using sudent_ID
    def save(self, student: Student) -> None: 
        self.data_store.students[student.user_id] = student
    
    def find_by_id(self, student_id: str) -> Optional[Student]:
        return self.data_store.students.get(student_id)
    
    def find_all(self) -> List[Student]:
        return list(self.data_store.students.values())
    
    def find_by_major(self, major: str) -> List[Student]:
        return [student for student in self.data_store.students.values() 
                if student.major == major]
    
    def find_by_advisor(self, advisor_email: str) -> List[Student]:
        return [student for student in self.data_store.students.values() 
                if student.advisor_email == advisor_email]
    
    def find_active_students(self) -> List[Student]:
        return [student for student in self.data_store.students.values() 
                if student.is_active]
    
    def delete(self, student_id: str) -> bool:
        if student_id in self.data_store.students:
            del self.data_store.students[student_id]
            return True
        return False
    
    def get_count(self) -> int:
        return len(self.data_store.students)
    
    def get_students_by_gpa_range(self, min_gpa: float, max_gpa: float) -> List[Student]:
        return [student for student in self.data_store.students.values() 
                if min_gpa <= student.get_gpa() <= max_gpa]
