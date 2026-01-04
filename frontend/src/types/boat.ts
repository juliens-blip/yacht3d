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
  plans: Record<string, string>;
}

export interface GenerateModelResponse {
  boat_id: string;
  model_url: string;
}
