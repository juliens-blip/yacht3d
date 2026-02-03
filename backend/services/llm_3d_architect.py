import os
import json
import logging
import backoff
from typing import Dict, Optional, Any, List
from pathlib import Path

# Configure logging
logger = logging.getLogger(__name__)

# Try to import google.generativeai, handle if missing
try:
    import google.generativeai as genai
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False
    logger.warning("google-generativeai package not found. LLM features will be disabled.")


SYSTEM_PROMPT = """
You are a Naval Architect Expert AI with advanced spatial reasoning.
Your Goal: Analyze yacht brochure photos to extract PRECISE geometric control points for a 3D generative model.

Input:
- Boat Params (LOA, Beam).
- Images (Top View, Side View, 3/4 View).

Output (JSON):
{
  "hull_profile": {
    # Top View Width Factors [0..1] along normalized length.
    # 0.0 = Bow, 1.0 = Stern.
    "width_factors": [
      [0.0, 0.0],
      [0.1, 0.4],
      [0.3, 0.9],
      [0.5, 1.0],
      [0.8, 0.95],
      [1.0, 0.9]
    ],
    "bow_shape": "vertical",
    "bow_angle_deg": 85
  },
  "sheer_line": {
     "height_factors": [
       [0.0, 1.2],
       [0.5, 1.0],
       [1.0, 0.9]
     ]
  },
  "superstructure": {
    "style": "curved_modern",
    "decks": [
      { "level": 1, "name": "main", "length_pct": 0.7, "width_pct": 0.9, "offset_x_pct": 0.1, "is_open_rear": true },
      { "level": 2, "name": "upper", "length_pct": 0.5, "width_pct": 0.8, "offset_x_pct": 0.15, "is_open_rear": true },
      { "level": 3, "name": "sun",   "length_pct": 0.3, "width_pct": 0.6, "offset_x_pct": 0.2, "hardtop": true }
    ]
  },
  "materials": {
    "hull_color_hex": "#001A33",
    "superstructure_color_hex": "#F0F0F0",
    "deck_wood_tone": "teak_warm",
    "glass_tint": "black"
  }
}

CRITICAL RULES:
1. Look at the PHOTOS. If the boat has a Vertical Bow (Axcopar/Wally style), `bow_angle_deg` must be ~90.
2. If the boat is a Classic Yacht, `bow_shape` is "raked" (45 deg).
3. Extract `hull_color_hex` from the image pixels.
4. Output CONTROL POINTS for splines, not just dimensions.
"""

class LLM3DArchitect:
    def __init__(self):
        self.api_key = os.environ.get("GEMINI_API_KEY")
        self.model = None
        if HAS_GENAI and self.api_key:
            genai.configure(api_key=self.api_key)
            # Use gemini-1.5-flash for speed/cost balance, or 2.0 if available
            self.model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            logger.warning("LLM3DArchitect disabled: Missing GEMINI_API_KEY or google-generativeai package.")

    def design_yacht(self, boat_params: Dict, images: Optional[List[Path]] = None) -> Dict:
        """
        Generate a 3D construction plan (JSON) using the LLM with Vision.
        """
        if not self.model:
            logger.error("LLM model not initialized.")
            return None

        # Prepare context from boat_params
        params_str = json.dumps(boat_params, indent=2)
        
        user_message = f"""
        Voici les paramètres du yacht :
        {params_str}
        
        Analyse les images fournies (si présentes) pour comprendre la géométrie réelle du bateau :
        1. Forme de coque (étrave droite, inversée, élancée ?).
        2. Superstructure : combien de niveaux ? Forment-elles des blocs ou des courbes ?
        3. Features visibles (piscine, radar arch, hardtop).

        Génère le geometry_plan et rendering_plan json pour ce bateau.
        Adapte 'hull.sections' et 'superstructure' pour coller au VISUEL.
        """

        # Load images
        content_parts = [SYSTEM_PROMPT, user_message]
        
        if images:
            import PIL.Image
            for img_path in images[:4]: # Limit to 4 images max context
                try:
                    img = PIL.Image.open(str(img_path))
                    content_parts.append(img)
                    logger.info(f"Added image context: {img_path.name}")
                except Exception as e:
                    logger.warning(f"Could not load image {img_path}: {e}")

        try:
            response = self._call_llm(content_parts)
            return self._parse_response(response)
        except Exception as e:
            logger.error(f"Error calling LLM: {e}")
            return None

    @backoff.on_exception(backoff.expo, Exception, max_tries=3)
    def _call_llm(self, content_parts: list):
        # Gemini supports mixed content list
        response = self.model.generate_content(
            content_parts,
            generation_config={"response_mime_type": "application/json"}
        )
        return response.text

    def _parse_response(self, response_text: str) -> Dict:
        """Clean and parse JSON from LLM response."""
        try:
            # Remove markdown code blocks if present
            cleaned = response_text.replace("```json", "").replace("```", "").strip()
            return json.loads(cleaned)
        except json.JSONDecodeError:
            logger.error(f"Failed to parse LLM response JSON: {response_text[:100]}...")
            raise

# Singleton instance
architect = LLM3DArchitect()
