export interface BoatParams {
  model_name: string;
  loa_m: number;
  beam_m: number;
  draft_m: number;
  decks: number;
  has_aft_pool: boolean;
  has_bow_jacuzzi: boolean;
  has_side_balcony: boolean;
  style: string;
}

export interface UploadResponse {
  boat_id: string;
  boat_params: BoatParams;
}

export interface BoatResponse {
  boat_params: BoatParams;
  model_url: string | null;
  splat_url?: string | null;
  hotspots?: Hotspot[];
  plans: Record<string, string>;
}

export interface PlanRef {
  deck: string;
  x: number;
  y: number;
}

export interface Hotspot {
  id: string;
  position: [number, number, number];
  label: string;
  description?: string;
  plan_ref?: PlanRef | null;
}

export interface GenerateModelResponse {
  boat_id: string;
  model_url: string;
}
