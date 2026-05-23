from pydantic import BaseModel
from typing import Optional

class CodeChunk(BaseModel):
    text: str
    start_line: int
    end_line: int
    node_type: str
    file_path: Optional[str] = None
    symbol_name: Optional[str] = None
    symbol_type: Optional[str] = None
    method: Optional[str] = None
    path: Optional[str] = None
    language: Optional[str] = None
    is_definition: Optional[bool] = None
