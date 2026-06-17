
from pydantic import BaseModel,Field,field_validator,StrictStr,StrictInt,StrictFloat
from typing import List,Annotated

Amount = StrictFloat|StrictInt

class EmployeeInput(BaseModel):
    name:StrictStr = Field(...,min_length= 1)
    last:StrictStr = Field (...,min_length =1)
    pay:Annotated[Amount,Field(gt=0)]
    
    @field_validator('name','last' ,mode='before')
    @classmethod
    def clean_employees(cls,value: str):
        
        if isinstance(value,str):
            return value.strip().title() 
        return value
        
        
    
    
    
class EmployeeBatch(BaseModel):
    records :List[EmployeeInput]
    
    
class ValidatedEmployee(BaseModel):
    
    first :StrictStr
    last :StrictStr
    pay:Amount
    email:StrictStr
