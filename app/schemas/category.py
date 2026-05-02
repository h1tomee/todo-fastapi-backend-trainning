from pydantic import BaseModel

class Categories(BaseModel):
    id: str
    name: str


class CategoriesName(BaseModel):
    name: str