import logging
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Optional

# Add scripts directory to path for imports
SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from services.blender_pipeline import generate_with_blender
from services.image_analyzer import build_silhouette_curve
from services.plan_analyzer import build_width_profile

logger = logging.getLogger(__name__)

# Feature flag: use new wireframe generator (True) or legacy solid model (False)
USE_WIREFRAME_GENERATOR = True


def generate_3d_model(
    boat_params: Dict,
    boat_id: str,
    models_dir: Path,
    base_model_path: Path,
    source_images: Optional[List[Path]] = None,
    plan_images: Optional[List[Path]] = None,
    debug_dir: Optional[Path] = None,
) -> Path:
    """
    Generate a 3D model for the boat.

    Uses the new wireframe generator by default for professional blueprint-style rendering.
    Falls back to Blender pipeline or base model copy if wireframe generation fails.
    """
    filename = f"{boat_id}.glb" if boat_id.startswith("boat_") else f"boat_{boat_id}.glb"
    output_path = models_dir / filename

    # Try wireframe generator first (new default)
    if USE_WIREFRAME_GENERATOR:
        # 1. Try LLM Generation (AI Architect)
        try:
            from services.llm_3d_architect import architect
            if architect.model:
                logger.info("Designing yacht with LLM Architect (Multimodal Vision)...")
                # Combine marketing images and plan images for context
                context_images = (source_images or []) + (plan_images or [])
                # Filter valid
                context_images = [p for p in context_images if p.exists()]
                
                plan = architect.design_yacht(boat_params, images=context_images)
                
                if plan:
                    # Save plan for debugging
                    if debug_dir:
                        import json
                        try:
                            (debug_dir / f"{boat_id}_plan.json").write_text(json.dumps(plan, indent=2))
                        except Exception:
                            pass
                    
                    from generate_realistic import main as gen_main
                    import sys
                    
                    # Hack: pass args via sys.argv for the script main()
                    # Improve this later by making main accept args
                    import subprocess
                    
                    script_path = SCRIPTS_DIR / "generate_realistic.py"
                    plan_path = debug_dir / f"{boat_id}_plan.json"
                    
                    # Ensure plan reflects new structure "boat_params" + "geometry_plan" in root
                    # The Architect V2 returns keys in root.
                    if "hull_profile" in plan:
                         # V2
                         full_plan = plan
                         full_plan["boat_params"] = boat_params
                    else:
                         # V1 Fallback
                         full_plan = {"boat_params": boat_params, "geometry_plan": plan.get("geometry_plan", {})}

                    plan_path.write_text(json.dumps(full_plan))
                    
                    subprocess.run([sys.executable, str(script_path), str(plan_path), str(output_path)], check=True)
                    
                    logger.info("Realistic 3D model generated successfully.")
                    return output_path
        except Exception as e:
            logger.error(f"LLM Architecture failed: {e}")

    # Prepare Blender inputs from images/plans (if any)
    silhouette = []
    if source_images:
        debug_path = debug_dir / f"{boat_id}_silhouette.png" if debug_dir else None
        silhouette = build_silhouette_curve(source_images, debug_path=debug_path)

    width_profile: List[List[float]] = []
    if plan_images:
        candidates = [path for path in plan_images if path.exists()]
        debug_path = debug_dir / f"{boat_id}_plan_mask.png" if debug_dir else None
        if candidates:
            width_profile = build_width_profile(candidates, debug_path=debug_path)

    # 2. If we have usable silhouettes/plan data, try Blender before procedural wireframe.
    if silhouette or width_profile:
        try:
            work_dir = models_dir / f"{boat_id}_blender"
            return generate_with_blender(
                boat_params=boat_params,
                silhouette=silhouette or [],
                width_profile=width_profile or [],
                output_path=output_path,
                work_dir=work_dir,
            )
        except Exception as exc:
            logger.warning("Blender generation failed, falling back to procedural wireframe: %s", exc)

    # 3. Fallback to procedural wireframe (Legacy)
    try:
        from create_wireframe_model import generate_wireframe_model
        logger.info("Fallback: Generating procedural wireframe model for %s", boat_id)
        return generate_wireframe_model(boat_params, output_path)
    except Exception as exc:
        logger.warning("Wireframe generation failed, trying base model: %s", exc)

    # Final fallback: copy base model
    if base_model_path.exists():
        shutil.copyfile(base_model_path, output_path)
        return output_path

    output_path.write_bytes(b"")
    return output_path
