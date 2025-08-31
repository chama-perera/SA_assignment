# data storage for NexusEnroll system

class DataStore:
    # central data storage for all entities in the system 
    def __init__(self) -> None:
        self.students = {} # std_id - student object
        self.faculties = {} # faculty_id - faculty object
        self.admons = {} # admin_id - admin object
        self.courses = {} # couser_id - course object

        self.enrollments = {} # enrollment_id - enrollment object

        self.semensters = ["2025 first semester", "2025 second semester"]
        self.departments = ["Computer Science", "Mathematics", "Physics", "Chemistry", "Biology"]

    def get_student_count(self) -> int:
        return len(self.students)
    
    def get_faculty_count(self) -> int:
        return len(self.faculties)
    
    def get_admin_count(self) -> int:
        return len(self.admons)
    
    def get_course_count(self) -> int:
        return len(self.courses)
    
    def get_enrollment_count(self) -> int:
        return len(self.enrollments)

    def clear_all_data(self) -> None:
        self.students.clear()
        self.faculties.clear()
        self.admons.clear()
        self.courses.clear()
        self.enrollments.clear()

    def get_system_stats(self) -> dict:
        return {
            "student_count": self.get_student_count(),
            "faculty_count": self.get_faculty_count(),
            "admin_count": self.get_admin_count(),
            "course_count": self.get_course_count(),
            "enrollment_count": self.get_enrollment_count()
        }
    
    