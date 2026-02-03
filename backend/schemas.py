from typing import Dict, List, Optional

from pydantic import BaseModel, Field, conlist, field_validator


class BoatParams(BaseModel):
    model_name: str = Field(default="unknown_model")
    loa_m: float = Field(default=0.0, ge=0.0)
    beam_m: float = Field(default=0.0, ge=0.0)
    draft_m: float = Field(default=0.0, ge=0.0)
    decks: int = Field(default=0, ge=0)
    has_aft_pool: bool = False
    has_bow_jacuzzi: bool = False
    has_side_balcony: bool = False
    style: str = Field(default="modern_explorer")


class UploadResponse(BaseModel):
    boat_id: str
    boat_params: BoatParams


class GenerateModelRequest(BaseModel):
    boat_id: Optional[str] = None
    boat_params: Optional[BoatParams] = None


class GenerateModelResponse(BaseModel):
    boat_id: str
    model_url: str


class PlanRef(BaseModel):
    deck: str
    x: float
    y: float


class Hotspot(BaseModel):
    id: str = Field(min_length=1, max_length=100, pattern=r"^[a-zA-Z0-9_-]+$")
    position: conlist(float, min_length=3, max_length=3)  # x, y, z
    label: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    plan_ref: Optional[PlanRef] = None

    @field_validator("position")
    @classmethod
    def validate_position(cls, value: List[float]) -> List[float]:
        for coord in value:
            if coord != coord:  # NaN
                raise ValueError("Position contains NaN")
            if coord == float("inf") or coord == float("-inf"):
                raise ValueError("Position contains infinite value")
            if not -1000.0 <= coord <= 1000.0:
                raise ValueError("Position coordinate out of bounds (-1000..1000)")
        return value

    @field_validator("label", "description", mode="before")
    @classmethod
    def strip_text(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return value
        return value.strip()


class HotspotsUpdate(BaseModel):
    hotspots: List[Hotspot] = Field(default_factory=list)


class SplatResponse(BaseModel):
    splat_url: Optional[str] = None


class HotspotsResponse(BaseModel):
    hotspots: List[Hotspot] = Field(default_factory=list)


class UploadSplatResponse(BaseModel):
    splat_url: str


class BoatResponse(BaseModel):
    boat_params: BoatParams
    model_url: Optional[str] = None
    splat_url: Optional[str] = None
    hotspots: List[Hotspot] = Field(default_factory=list)
    plans: Dict[str, str] = Field(default_factory=dict)
