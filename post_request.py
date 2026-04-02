from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import json


class Patient(BaseModel):
    id: Annotated[str, Field(..., description='Id of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City of the patient')]
    age: Annotated[int, Field(..., gt=0, lt=50, description='Age of the patient')]  # FIXED
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender')]
    height: Annotated[float, Field(..., description='Height in meters')]
    weight: Annotated[float, Field(..., description='Weight in kg')]

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)

    @computed_field
    @property
    def category(self):   # FIXED name (was "property")
        if self.bmi < 18.5:
            return 'underweight'
        elif self.bmi < 25:
            return 'normal'
        elif self.bmi < 30:
            return 'overweight'   # FIXED
        else:
            return 'obese'        # FIXED


app = FastAPI()


def load_data():
    try:
        with open('patients.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}   # FIXED (important)


def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f, indent=4)   # better formatting


@app.post('/create')
def create_patient(patient: Patient):
    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exists')

    # FIXED: include computed fields if needed
    data[patient.id] = patient.model_dump(exclude={'id'})

    save_data(data)

    return JSONResponse(
        status_code=201,
        content={"message": "Patient created successfully"}  # FIXED response format
    )