from pydantic import BaseModel

class comments(BaseModel):
    postId : int
    id: int
    name: str
    email: str
    body: str