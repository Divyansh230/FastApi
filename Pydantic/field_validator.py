from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact: Dict[str, str]

    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        valid_domain = ['hdfc.com', 'icici.com']
        domain = v.split('@')[-1]
        if domain not in valid_domain:
            raise ValueError(f'Invalid email address {v}')
        return v

    @field_validator('name')
    @classmethod
    def transform_name(cls, v):
        return v.upper()

   


# ✅ VALID DATA
try:
    patient1 = Patient(
        name="Divyansh",
        email="divyansh@hdfc.com",   # ✅ allowed domain
        age=23,
        weight=70.5,
        married=False,
        allergies=["dust"],
        contact={"phone": "1234567890", "city": "Lucknow"}
    )
    print("Valid Patient Created:")
    print(patient1)
except Exception as e:
    print("Error:", e)



try:
    patient2 = Patient(
        name="Hero",
        email="hero@gmail.com",
        age=18,
        weight=65.0,
        married=True,
        allergies=["pollen"],
        contact={"phone": "9876543210", "city": "Delhi"}
    )
    print(patient2)
except Exception as e:
    print("\nValidation Error:")
    print(e)