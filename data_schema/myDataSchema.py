from pydantic import BaseModel

class MyDataType(BaseModel):
    is_query_valid: bool
    details: str = ""