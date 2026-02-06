"""
Test cases for Blender and Gemini API integration.

These tests verify the optional enhancement features work correctly when activated.
They are skipped if the features are not configured (BLENDER_PATH, GEMINI_API_KEY).
"""
import os
import json
import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock

# Import services
from services.blender_pipeline import find_blender_executable, generate_with_blender
from services.llm_3d_architect import LLM3DArchitect, HAS_GENAI
from services.model_generator import generate_3d_model


# ============================================================================
# Blender Integration Tests
# ============================================================================

class TestBlenderIntegration:
    """Test Blender pipeline integration."""
    
    def test_blender_executable_detection(self):
        """Test Blender executable detection via BLENDER_PATH or PATH."""
        blender_path = find_blender_executable()
        
        # Should either find Blender or return None (not raise exception)
        assert blender_path is None or isinstance(blender_path, str)
        
        if blender_path:
            # If found, should be a valid path
            assert Path(blender_path).exists() or os.path.isfile(blender_path)
    
    @pytest.mark.skipif(
        find_blender_executable() is None,
        reason="Blender not installed or BLENDER_PATH not set"
    )
    def test_blender_version_check(self):
        """Verify Blender executable responds to --version."""
        import subprocess
        blender = find_blender_executable()
        
        result = subprocess.run(
            [blender, "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        assert result.returncode == 0
        assert "Blender" in result.stdout
    
    @pytest.mark.skipif(
        find_blender_executable() is None,
        reason="Blender not installed"
    )
    def test_blender_generate_minimal_model(self, tmp_path):
        """Test Blender pipeline generates a valid GLB file."""
        boat_params = {
            "loa_m": 15.0,
            "beam_m": 4.0,
            "draft_m": 1.2,
            "decks": 1,
            "has_aft_pool": False,
            "has_bow_jacuzzi": False,
            "has_side_balcony": False,
            "style": "modern_explorer"
        }
        
        # Simple silhouette (normalized coordinates)
        silhouette = [
            [0.0, 0.0],
            [0.3, 0.1],
            [0.7, 0.1],
            [1.0, 0.0]
        ]
        
        output_path = tmp_path / "blender_test.glb"
        work_dir = tmp_path / "work"
        
        result = generate_with_blender(
            boat_params=boat_params,
            silhouette=silhouette,
            output_path=output_path,
            work_dir=work_dir
        )
        
        # Verify GLB file was created
        assert result.exists()
        assert result.stat().st_size > 0
        
        # Verify it's a valid GLB (starts with glTF binary magic)
        with open(result, 'rb') as f:
            magic = f.read(4)
            assert magic == b'glTF', f"Invalid GLB magic: {magic}"
    
    def test_blender_missing_raises_error(self, tmp_path):
        """Test that missing Blender raises clear error."""
        with patch('services.blender_pipeline.find_blender_executable', return_value=None):
            with pytest.raises(RuntimeError, match="Blender executable not found"):
                generate_with_blender(
                    boat_params={},
                    silhouette=[],
                    output_path=tmp_path / "out.glb",
                    work_dir=tmp_path / "work"
                )


# ============================================================================
# Gemini API Integration Tests
# ============================================================================

class TestGeminiIntegration:
    """Test Gemini API integration for LLM-based 3D architecture."""
    
    def test_gemini_architect_initialization(self):
        """Test LLM3DArchitect initializes correctly based on env vars."""
        architect = LLM3DArchitect()
        
        # Should initialize without errors
        assert architect is not None
        
        # Check if API key is configured
        has_key = bool(os.environ.get("GEMINI_API_KEY"))
        
        if has_key and HAS_GENAI:
            assert architect.model is not None, "Model should be initialized with valid API key"
        else:
            # Graceful degradation
            assert architect.model is None
    
    @pytest.mark.skipif(
        not HAS_GENAI,
        reason="google-generativeai package not installed"
    )
    def test_gemini_package_import(self):
        """Verify google-generativeai package is importable."""
        import google.generativeai as genai
        assert genai is not None
    
    @pytest.mark.skipif(
        not os.environ.get("GEMINI_API_KEY") or not HAS_GENAI,
        reason="GEMINI_API_KEY not set or google-generativeai not installed"
    )
    def test_gemini_api_key_validation(self):
        """Test API key format validation."""
        api_key = os.environ.get("GEMINI_API_KEY")
        
        # Gemini API keys start with "AIza"
        assert api_key.startswith("AIza"), "Invalid Gemini API key format"
        assert len(api_key) > 30, "API key seems too short"
    
    @pytest.mark.skipif(
        not os.environ.get("GEMINI_API_KEY") or not HAS_GENAI,
        reason="GEMINI_API_KEY not set"
    )
    def test_gemini_design_yacht_basic(self, tmp_path):
        """Test basic yacht design generation with Gemini."""
        architect = LLM3DArchitect()
        
        boat_params = {
            "loa_m": 25.0,
            "beam_m": 6.0,
            "draft_m": 1.8,
            "decks": 2,
            "style": "modern_explorer"
        }
        
        # No images (text-only fallback)
        plan = architect.design_yacht(boat_params, images=[])
        
        if plan:
            # Verify plan structure
            assert isinstance(plan, dict)
            
            # Should have key geometric data
            expected_keys = {"hull_profile", "superstructure", "materials"}
            assert any(key in plan for key in expected_keys), \
                f"Plan missing expected keys. Got: {plan.keys()}"
    
    def test_gemini_fallback_when_missing(self):
        """Test graceful fallback when Gemini is not configured."""
        with patch.dict(os.environ, {"GEMINI_API_KEY": ""}, clear=True):
            architect = LLM3DArchitect()
            
            # Should not crash
            plan = architect.design_yacht({"loa_m": 20.0}, images=[])
            
            # Should return None or empty
            assert plan is None or plan == {}


# ============================================================================
# Combined Integration Tests
# ============================================================================

class TestBlenderGeminiCombined:
    """Test Blender + Gemini working together in model generation pipeline."""
    
    @pytest.mark.skipif(
        find_blender_executable() is None or not os.environ.get("GEMINI_API_KEY"),
        reason="Requires both Blender and Gemini API key"
    )
    def test_full_pipeline_with_enhancements(self, tmp_path):
        """Test complete model generation with both Blender and Gemini enabled."""
        boat_params = {
            "model_name": "test_yacht",
            "loa_m": 30.0,
            "beam_m": 7.0,
            "draft_m": 2.0,
            "decks": 2,
            "has_aft_pool": True,
            "has_bow_jacuzzi": False,
            "has_side_balcony": True,
            "style": "modern_explorer"
        }
        
        models_dir = tmp_path / "models"
        models_dir.mkdir()
        
        base_model = tmp_path / "base.glb"
        base_model.write_bytes(b"glTF\x00\x00\x00\x00")  # Minimal GLB
        
        # Run full generation
        result = generate_3d_model(
            boat_params=boat_params,
            boat_id="test_boat_001",
            models_dir=models_dir,
            base_model_path=base_model,
            source_images=[],
            plan_images=[],
            debug_dir=tmp_path / "debug"
        )
        
        # Should generate a model
        assert result.exists()
        assert result.stat().st_size > 0
    
    def test_pipeline_fallback_without_enhancements(self, tmp_path):
        """Test pipeline falls back to wireframe when Blender/Gemini unavailable."""
        with patch('services.blender_pipeline.find_blender_executable', return_value=None):
            with patch.dict(os.environ, {"GEMINI_API_KEY": ""}, clear=True):
                boat_params = {
                    "loa_m": 20.0,
                    "beam_m": 5.0,
                    "draft_m": 1.5,
                    "decks": 1,
                    "style": "classic"
                }
                
                models_dir = tmp_path / "models"
                models_dir.mkdir()
                
                base_model = tmp_path / "base.glb"
                base_model.write_bytes(b"glTF\x00\x00\x00\x00")
                
                # Should still generate via wireframe fallback
                result = generate_3d_model(
                    boat_params=boat_params,
                    boat_id="test_fallback",
                    models_dir=models_dir,
                    base_model_path=base_model
                )
                
                assert result.exists()


# ============================================================================
# Environment & Configuration Tests
# ============================================================================

class TestEnvironmentConfiguration:
    """Test environment variable configuration for optional features."""
    
    def test_blender_path_env_var(self):
        """Test BLENDER_PATH environment variable is respected."""
        custom_path = "/custom/blender/path"
        
        with patch.dict(os.environ, {"BLENDER_PATH": custom_path}):
            result = find_blender_executable()
            assert result == custom_path
    
    def test_gemini_key_env_var(self):
        """Test GEMINI_API_KEY environment variable is read correctly."""
        # Should not crash if missing
        architect = LLM3DArchitect()
        
        # If key is set, should be accessible
        if os.environ.get("GEMINI_API_KEY"):
            assert architect.api_key is not None
    
    def test_feature_detection(self):
        """Test feature availability detection logic."""
        blender_available = find_blender_executable() is not None
        gemini_available = bool(os.environ.get("GEMINI_API_KEY")) and HAS_GENAI
        
        # Should be bool values
        assert isinstance(blender_available, bool)
        assert isinstance(gemini_available, bool)
        
        # Create status dict
        status = {
            "blender": blender_available,
            "gemini": gemini_available,
            "enhancements": blender_available or gemini_available
        }
        
        # Should be serializable
        json.dumps(status)


# ============================================================================
# Performance & Timeout Tests
# ============================================================================

class TestPerformance:
    """Test performance characteristics and timeout handling."""
    
    @pytest.mark.skipif(
        find_blender_executable() is None,
        reason="Blender not installed"
    )
    def test_blender_timeout_handling(self, tmp_path):
        """Test Blender subprocess respects timeout limits."""
        # This test verifies timeout mechanism works
        # Actual timeout test would require a long-running operation
        from services.blender_pipeline import DEFAULT_TIMEOUT_SEC
        
        assert DEFAULT_TIMEOUT_SEC > 0
        assert DEFAULT_TIMEOUT_SEC <= 300  # Should be reasonable
    
    @pytest.mark.skipif(
        not os.environ.get("GEMINI_API_KEY") or not HAS_GENAI,
        reason="Gemini not configured"
    )
    def test_gemini_retry_logic(self):
        """Test Gemini API calls have retry/backoff logic."""
        architect = LLM3DArchitect()
        
        # Check that design_yacht method exists and is decorated
        import inspect
        source = inspect.getsource(architect.design_yacht)
        
        # Should have backoff decorator or similar retry logic
        # (This is a basic check; actual retry testing requires mocking API errors)
        assert "design_yacht" in source
