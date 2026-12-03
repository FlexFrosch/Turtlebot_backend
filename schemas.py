from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from typing import Literal

class MapCreate(BaseModel):
    name:str = Field(min_length=1)
    created_at: datetime
    source: Literal["odometry_baseline", "slam_toolbox"]
    frame: str

    resolution: float = Field(gt=0)
    height: int = Field(gt=0)
    width: int = Field(gt=0)

    origin_x: float
    origin_y: float
    origin_yaw: float

    data: list[int]

    @model_validator(mode="after")
    def check_data(self):
        if len(self.data) != self.width * self.height:
            raise ValueError("Falsche Anzahl an Rasterdaten")

        for value in self.data:
            if value < -1 or value > 100:
                raise ValueError("Ungültiger Rasterwert")

        return self
    
