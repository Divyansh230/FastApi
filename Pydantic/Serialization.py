from pydantic import BaseModel

class Address(BaseModel):
    street_address: str
    city: str
    state: str
    zip_code: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address


# ✅ Creating object
patient_data = {
    "name": "Divyansh",
    "gender": "Male",
    "age": 23,
    "address": {
        "street_address": "123 MG Road",
        "city": "Lucknow",
        "state": "UP",
        "zip_code": "226001"
    }
}

p1 = Patient(**patient_data)
t=p1.model_dump()
t2=p1.model_dump_json()
print(t2)
print(t)
print(p1)