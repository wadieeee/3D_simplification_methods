import open3d as o3d
import numpy as np

# -----------------------------
# 1. Load the mesh
# -----------------------------
mesh = o3d.io.read_triangle_mesh("cat.obj")
mesh.compute_vertex_normals()
print(f"Original mesh vertices: {len(mesh.vertices)}")

# -----------------------------
# 2. Vertex clustering simplification
# -----------------------------
# Voxel size controls the coarseness of the simplification
voxel_size = 5  # Adjust smaller for finer mesh, bigger for more simplification
simplified_mesh = mesh.simplify_vertex_clustering(
    voxel_size=voxel_size,
    contraction=o3d.geometry.SimplificationContraction.Average
)
simplified_mesh.compute_vertex_normals()
print(f"Simplified mesh vertices: {len(simplified_mesh.vertices)}")

# -----------------------------
# 3. Wireframe visualization function
# -----------------------------
def show_mesh_wireframe(mesh, title="Mesh"):
    mesh.compute_vertex_normals()
    vis = o3d.visualization.Visualizer()
    vis.create_window(window_name=title)
    vis.add_geometry(mesh)

    opt = vis.get_render_option()
    opt.mesh_show_wireframe = True        # Show triangles
    opt.mesh_show_back_face = True
    opt.line_width = 1.5

    vis.run()
    vis.destroy_window()

# -----------------------------
# 4. Render simplified mesh
# -----------------------------
show_mesh_wireframe(simplified_mesh, "Cat Simplified Wireframe")
