from pydantic import BaseModel
import datetime

class ItemContract(BaseModel):

        item_description: str
        quantity: int
        unit_price: float
        total_price: float

class Contract(BaseModel):
    contract_ref: str | None=None
    grand_total: float
    execution_date: datetime.date
    bill_of_quantities: list[ItemContract]


schema=Contract.model_json_schema()

