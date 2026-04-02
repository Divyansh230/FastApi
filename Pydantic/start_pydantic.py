from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List, Dict,Optional,Annotated

class Patient(BaseModel):
    first_name: Annotated[str,Field(max_length=50,min_length=5,title='Name of the Patient',description='The first name of the patient')]
    age: int=Field(gt=0,lt=100)
    linkedin: AnyUrl
    email: EmailStr
    patient_infor: Dict
    email: EmailStr
    weight: float
    is_married: bool
    allergies: Optional[List[str]]=None
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):
    print(patient.first_name)
    print(patient.age)
    print('inserted into db')


patient_info = {
    'first_name': 'Hero',   # ✅ fixed key
    'age': 18,
    'weight': 75.1,
    'is_married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'email': 'abc@gmail.com',
        'phone': '724427',
        'address': 'lko'
    }
}

p1 = Patient(**patient_info)

insert_patient_data(p1)