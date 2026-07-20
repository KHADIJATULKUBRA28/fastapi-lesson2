from pydantic import BaseModel, ConfigDict


class StudentBase(BaseModel):
    name: str
    age: int
    department: str


class StudentCreate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)