from abc import ABC, abstractmethod
import email
from multiprocessing import Value
from tokenize import OP
from typing import List, Optional, Self
from datetime import datetime


class User(ABC):
    # Abstact class for all users in NexusEnroll system
    # This follows the Template Method pattern and provides a common interface
    # for Student, Faculty, and Admin classes.
    # 
    def __init__(self, user_id:str, name: str, email: str, phone: Optional[str] = None) -> None:
        self._user_id = user_id
        self._name = name
        self._email = email
        self._created_at = datetime.now()
        self._phone = phone
        self._is_active = True

    @property
    def user_id(self) -> str:
        return self._user_id

    @property
    def name(self) -> str:
        return self._name
    
    @name.setter
    def name(self, name: str) -> None:
        if not name or not name.strip():
            raise ValueError("Name cannot be empty")
        self._name = name.strip()
    
    @property
    def email(self) -> str:
        return self._email
    
    @email.setter
    def email(self, email: str) -> None:
        if not email or '@' not in email:
            raise ValueError("Invalid email address")
        self._email = email

    @property
    def phone(self)-> Optional[str]:
        return self._phone

    @phone.setter
    def phone(self, phone: Optional[str]) -> None:
        if phone and not phone.isdigit():
            raise ValueError("Phone number must be digits only")
        self._phone = phone

    @property
    def is_active(self) -> bool:
        return self._is_active

    @is_active.setter
    def is_active(self, is_active: bool) -> None:
        self._is_active = is_active

    @property
    def created_at(self) -> datetime:
        return self._created_at

    #abstract method must be implemented by the subclasses
    @abstractmethod
    def get_role(self) -> str:
        # to get the role of the user
        pass 
    
    @abstractmethod
    def get_permissions(self) -> List[str]:
        # to get the permissions of the user
        pass

    def deactivate_account(self) -> None:
        self._is_active = False

    def activate_account(self) -> None:
        self._is_active = True

    def update_profile(self, name: Optional[str] = None, email: Optional[str] = None, 
                      phone: Optional[str] = None) -> None:
        if name is not None:
            self.name = name
        if email is not None:
            self.email = email
        if phone is not None:
            self.phone = phone

        
    def __str__(self) -> str:
        return f"{self.get_role().title()}(id={self._user_id}, name='{self._name}', email='{self._email}')"
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(user_id='{self._user_id}', name='{self._name}', email='{self._email}', is_active={self._is_active})"
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, User):
            return False
        return self._user_id == other._user_id
    