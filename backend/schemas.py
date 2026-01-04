from typing import Dict, Optional

from pydantic import BaseModel, Field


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


class BoatResponse(BaseModel):
    boat_params: BoatParams
    model_url: Optional[str] = None
    plans: Dict[str, str] = Field(default_factory=dict)
