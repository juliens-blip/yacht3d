"""Generate minimal PLY point cloud files for E2E splat testing."""
import struct
from pathlib import Path


def generate_minimal_ply(num_points: int = 100) -> bytes:
    """Generate a minimal binary PLY point cloud with random points.
    
    Args:
        num_points: Number of points to generate (default 100)
        
    Returns:
        bytes: Binary PLY file content
    """
    header = f"""ply
format binary_little_endian 1.0
comment Generated test PLY for yacht3d splat E2E testing
element vertex {num_points}
property float x
property float y
property float z
property uchar red
property uchar green
property uchar blue
end_header
"""
    
    # Generate simple point cloud in a cube pattern
    points = bytearray()
    for i in range(num_points):
        # Spread points in a 2x2x2 cube centered at origin
        x = (i % 5 - 2.0) * 0.5
        y = ((i // 5) % 5 - 2.0) * 0.5
        z = (i // 25 - 2.0) * 0.5
        
        # Simple color gradient
        r = int((i / num_points) * 255)
        g = 128
        b = 255 - int((i / num_points) * 255)
        
        # Pack as binary: 3 floats (x,y,z) + 3 unsigned chars (r,g,b)
        points += struct.pack('<fff', x, y, z)
        points += struct.pack('<BBB', r, g, b)
    
    return header.encode('ascii') + points


def save_test_ply(filepath: str | Path, num_points: int = 100) -> Path:
    """Generate and save a test PLY file.
    
    Args:
        filepath: Output path for the PLY file
        num_points: Number of points to generate
        
    Returns:
        Path: Path to the saved file
    """
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    ply_data = generate_minimal_ply(num_points)
    path.write_bytes(ply_data)
    
    return path


if __name__ == "__main__":
    # Generate sample test files when run directly
    test_dir = Path(__file__).parent / "test_assets"
    test_dir.mkdir(exist_ok=True)
    
    # Small file for quick tests
    small = save_test_ply(test_dir / "test_small.ply", num_points=100)
    print(f"✓ Generated {small} ({small.stat().st_size} bytes)")
    
    # Medium file for realistic testing
    medium = save_test_ply(test_dir / "test_medium.ply", num_points=1000)
    print(f"✓ Generated {medium} ({medium.stat().st_size} bytes)")
    
    # Verify header
    with open(small, 'rb') as f:
        header = f.read(200).decode('ascii', errors='ignore')
        assert header.startswith('ply\n'), "Invalid PLY header"
        print(f"✓ Valid PLY headers confirmed")
