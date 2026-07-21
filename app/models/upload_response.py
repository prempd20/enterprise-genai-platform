from pydantic import BaseModel


class UploadResponse(BaseModel):
    filename: str
    characters: int
    chunks: int
    message: str