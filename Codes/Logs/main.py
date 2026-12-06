
import json
import datetime
from pydantic import BaseModel,Field,field_validator, model_validator, ValidationError
from typing import Literal
import ollama


# with open('log.json','r') as f:
#     content=json.load(f)

class Log(BaseModel):
    timestamp: datetime.datetime
    service_id: str = Field(min_length=1)
    log_level: Literal["INFO", "ERROR","WARNING_HIGH"]
    error_code: str
    message: str


    @field_validator('message', 'service_id')
    @classmethod
    def validate_non_empty(cls, value):
        if value.strip() == "":
            raise ValueError('Field should not be empty')
        return value.strip()


    @model_validator(mode='after')
    def check_match(self):
        if self.log_level == "ERROR" and self.error_code.strip() == "":
            raise ValueError('Error code should not be empty')
        return self

class LogEval(Log):
    analysis: str = Field(min_length=20 ,default="No analysis provided")