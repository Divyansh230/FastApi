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
    address:Address
