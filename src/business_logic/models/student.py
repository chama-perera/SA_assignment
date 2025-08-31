# Student model - to be implemented
from typing import List, Dict, Optional
from datetime import datetime
from .user import User

class Student(User):
    def __init__(self, student_id: str, name: str, email: str, 
                 major: str = "", advisor_email: str = "", 
                 phone: Optional[str] = None):
        # Call parent constructor - student_id becomes user_id in parent
        super().__init__(student_id, name, email, phone)
        
        # Student-specific attributes
        self._major = major
        self._advisor_email = advisor_email
        self._enrolled_courses = []  # List of course IDs
        self._completed_courses = {}  # course_id -> grade
        self._waitlisted_courses = []  # List of course IDs
        self._academic_standing = "Good"  # Good, Warning, Probation, Suspended
        self._total_credits = 0.0
    
    # Student-specific properties
    @property
    def major(self) -> str:
        """Get the student's major."""
        return self._major
    
    @major.setter
    def major(self, value: str):
        """Set the student's major."""
        self._major = value
    
    @property
    def advisor_email(self) -> str:
        """Get the student's advisor email."""
        return self._advisor_email
    
    @advisor_email.setter
    def advisor_email(self, value: str):
        """Set the student's advisor email."""
        self._advisor_email = value
    
    @property
    def enrolled_courses(self) -> List[str]:
        """Get list of currently enrolled course IDs."""
        return self._enrolled_courses.copy()
    
    @property
    def completed_courses(self) -> Dict[str, float]:
        """Get dictionary of completed courses with grades."""
        return self._completed_courses.copy()
    
    @property
    def waitlisted_courses(self) -> List[str]:
        """Get list of waitlisted course IDs."""
        return self._waitlisted_courses.copy()
    
    @property
    def academic_standing(self) -> str:
        """Get the student's academic standing."""
        return self._academic_standing
    
    @academic_standing.setter
    def academic_standing(self, value: str):
        """Set the student's academic standing."""
        self._academic_standing = value
    
    @property
    def total_credits(self) -> float:
        """Get the total credits earned."""
        return self._total_credits
    
    @total_credits.setter
    def total_credits(self, value: float):
        """Set the total credits earned."""
        self._total_credits = value
    
    # Implementation of abstract methods from User class
    def get_role(self) -> str:
        """Get the student's role."""
        return "student"
    
    def get_permissions(self) -> List[str]:
        """Get the list of permissions for students."""
        return [
            "browse_courses",
            "enroll_course", 
            "drop_course",
            "view_schedule",
            "view_grades",
            "view_progress",
            "join_waitlist"
        ]
    
    # Simple data access methods (no business logic)
    def add_enrolled_course(self, course_id: str) -> None:
        """Add a course to enrolled courses list."""
        if course_id not in self._enrolled_courses:
            self._enrolled_courses.append(course_id)
    
    def remove_enrolled_course(self, course_id: str) -> None:
        """Remove a course from enrolled courses list."""
        if course_id in self._enrolled_courses:
            self._enrolled_courses.remove(course_id)
    
    def add_completed_course(self, course_id: str, grade: float) -> None:
        """Add a completed course with grade."""
        self._completed_courses[course_id] = grade
    
    def add_waitlisted_course(self, course_id: str) -> None:
        """Add a course to waitlist."""
        if course_id not in self._waitlisted_courses:
            self._waitlisted_courses.append(course_id)
    
    def remove_waitlisted_course(self, course_id: str) -> None:
        """Remove a course from waitlist."""
        if course_id in self._waitlisted_courses:
            self._waitlisted_courses.remove(course_id)
    
    def is_enrolled_in(self, course_id: str) -> bool:
        """Check if student is enrolled in a specific course."""
        return course_id in self._enrolled_courses
    
    def has_completed_course(self, course_id: str) -> bool:
        """Check if student has completed a specific course."""
        return course_id in self._completed_courses
    
    def get_course_grade(self, course_id: str) -> Optional[float]:
        """Get the grade for a completed course."""
        return self._completed_courses.get(course_id)
    
    def get_gpa(self) -> float:
        """Calculate the student's GPA."""
        if not self._completed_courses:
            return 0.0
        total_points = sum(self._completed_courses.values())
        return total_points / len(self._completed_courses)
    
    def __str__(self) -> str:
        """String representation of the student."""
        return f"Student(id={self._user_id}, name='{self._name}', major='{self._major}', enrolled={len(self._enrolled_courses)} courses)"
    
    def __repr__(self) -> str:
        """Detailed string representation for debugging."""
        return (f"Student(user_id='{self._user_id}', name='{self._name}', email='{self._email}', "
                f"major='{self._major}', advisor_email='{self._advisor_email}', "
                f"enrolled_courses={self._enrolled_courses}, completed_courses={self._completed_courses})")
        