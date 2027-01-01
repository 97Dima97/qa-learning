from pydantic import BaseModel

class CommentSchema(BaseModel):
	id :int
	postId: int
	name: str
	email: str
	body: str

