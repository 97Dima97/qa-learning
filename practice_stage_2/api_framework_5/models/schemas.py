from pydantic import BaseModel

class AlbumSchema(BaseModel):
    userId: int
    id: int
    title: str