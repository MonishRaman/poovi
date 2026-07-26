from pydantic import BaseModel


class DocumentCreate(BaseModel):

    filename: str

    title: str

    file_type: str

    size: int


class DocumentResponse(DocumentCreate):

    id: str

    status: str