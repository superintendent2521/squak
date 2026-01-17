from pydantic import BaseModel


class User(BaseModel):
    id: int
    email: str
    name: str
    followers: int
    post_count: int
