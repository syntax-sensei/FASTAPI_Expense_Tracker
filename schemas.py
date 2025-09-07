from pydantic import BaseModel, Field
from typing import Optional

class Expenses(BaseModel):
    amount: int
    item: str