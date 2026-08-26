from datetime import date
from pydantic import BaseModel, Field, HttpUrl

class RecommendationRequest(BaseModel):
    device_slug: str = Field(min_length=2, max_length=120)
    works: str = Field(pattern="^(yes|no|unsure)$")
    damaged: str = Field(pattern="^(yes|no|unsure)$")
    battery_hazard: str = Field(pattern="^(yes|no|na|unsure)$")
    goal: str = Field(pattern="^(keep|pass-on|recycle)$")

class Recommendation(BaseModel):
    pathway: str
    rationale: list[str]
    safety_notice: str | None = None
    next_action: str

class AnalyticsEventIn(BaseModel):
    name: str = Field(pattern="^(lesson_started|lesson_completed|quiz_attempted|quiz_completed|device_searched|device_identified|location_search|location_viewed|recommendation_viewed|3d_model_opened|component_selected|exploded_view_opened|3d_quiz_completed)$")
    payload: dict = Field(default_factory=dict)

class LocationCreate(BaseModel):
    name: str
    category: str
    address: str
    city: str | None = None
    country: str | None = None
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    accepted_items: list[str] = []
    opening_hours: str | None = None
    website: str | None = None
    verification_status: str = "unverified"
    source_name: str
    source_url: str
    last_verified: date | None = None
    active: bool = True

class LocationUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    address: str | None = None
    city: str | None = None
    country: str | None = None
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)
    accepted_items: list[str] | None = None
    opening_hours: str | None = None
    website: str | None = None
    active: bool | None = None

class VerificationCreate(BaseModel):
    status: str = Field(pattern="^(verified|unverified|needs-review)$")
    source_url: str = Field(min_length=8, max_length=500)
    notes: str | None = Field(default=None, max_length=2000)
