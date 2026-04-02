from pydantic import BaseModel, EmailStr,computed_field
from typing import List, Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi=self.weight/(self.height)**2
        return bmi