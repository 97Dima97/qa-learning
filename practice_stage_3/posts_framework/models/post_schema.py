from pydantic import BaseModel


class  PostSchema(BaseModel):
        id: int
        userId: int
        title: str
        body: str