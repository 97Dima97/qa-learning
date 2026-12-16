from pydantic import BaseModel

class  TodoSchema(BaseModel):
    userId: int
    id:  int
    title: str
    completed: bool