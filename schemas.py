from pydantic import BaseModel

class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes= True

class NewsCreate(BaseModel):
    title: str
    content: str
    category_id: int

class NewsResponse(BaseModel):
    id: int
    title: str
    content: str
    category_id: int

    class Config:
        from_attributes = True