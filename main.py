from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

users = []

class User(BaseModel):
    username: str = Field(min_length=3, max_length=20)
    age: int = Field(ge=18, le=120)
    bio: str = Field(default="No bio yet.", max_length=200)

@app.post("/register")
def register_user(user: User):
    users.append(user)
    return {
        "message": f"User '{user.username}' registered!",
        "user": user
    }

@app.get("/users")
def get_users():
    return users