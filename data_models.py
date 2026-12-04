from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class CreateJob(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1)
    priority: Literal["Low", "Medium", "High"]
    status: Literal["Pending", "Processing", "Completed", "Failed"] = "Pending"


class StatusUpdate(BaseModel):
    status: Literal["Pending", "Processing", "Completed", "Failed"]