from pydantic import BaseModel, Field
from faker import Faker
import time

fake = Faker()

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    is_active: bool

class FakeUserCreate(BaseModel):
    name: str = Field(default_factory=fake.name)
    email: str = Field(default_factory=lambda: f"fakeuser_{int(time.time())}_{fake.random_int(min=1, max=9999)}@testfakemail.com")
    password: str = Field(default_factory=lambda: fake.password(
        length=12, special_chars=True, digits=True, upper_case=True, lower_case=True
    ))
    is_active: bool = Field(default_factory=fake.pybool)

class  UserResponse(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool