from pydantic import BaseModel, Field
from typing import List

class CoordinateData(BaseModel):
    lat: float
    lon: float

class PollutantComponents(BaseModel):
    co: float
    no: float
    no2: float
    o3: float
    so2: float
    pm25: float = Field(alias="pm2_5")
    pm10: float
    nh3: float

class MainData(BaseModel):
    aqi: int

class PollutionDataPoint(BaseModel):
    dt: int
    main: MainData
    components: PollutantComponents

class AirPollutionResponse(BaseModel):
    coord: CoordinateData
    list: List[PollutionDataPoint]

