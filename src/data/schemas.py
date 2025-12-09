from pydantic import BaseModel
from typing import List, Optional

class Track(BaseModel):
    title: str
    artist: str
    genre: str
    popularity: int

class TrendData(BaseModel):
    tracks: List[Track]
    timestamp: str

class UserAccount(BaseModel):
    username: str
    email: Optional[str] = None
    subscription_type: str

class AnalysisResult(BaseModel):
    trend_data: List[TrendData]
    genre_distribution: dict
    most_popular_tracks: List[Track]