from pydantic import BaseModel, Field,computed_field,field_validator
from typing import Annotated,Literal
from configs.config import tier_1_cities,tier_2_cities


# define pydantic model for insurance data validation
class UserInput(BaseModel):
    age: Annotated[int,Field(...,ge=0,le=120,example=35,description="Age of the individual in years")]
    weight: Annotated[float,Field(...,ge=0,example=75.2,description="Weight of the individual in kilograms")]
    height: Annotated[float,Field(...,ge=0,example=1.75,description="Height of the individual in meters")]
    income_lpa: Annotated[float,Field(...,ge=0,example=12.5,description="Annual income in lakhs per annum")]
    smoker: Annotated[bool,Field(...,description="Whether the individual is a smoker or not")]
    city: Annotated[str,Field(...,example="Kolkata",description="City of residence")]
    occupation: Annotated[Literal['retired','freelancer','student','government_job','business_owner','unemployed','private_job'],Field(...,example="retired",description="Occupation of the individual")]

    @field_validator("city")
    @classmethod
    def validate_city_name(cls,v:str) -> str:
        return v.strip().title()
    

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)
    
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior"
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"
        
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3