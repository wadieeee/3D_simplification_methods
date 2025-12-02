import open3d as o3d

# -----------------------------
# 1. Load the mesh
# -----------------------------
mesh = o3d.io.read_triangle_mesh("cat.obj")
mesh.compute_vertex_normals()
print(f"Original mesh vertices: {len(mesh.vertices)}")
print(f"Original mesh triangles: {len(mesh.triangles)}")

# -----------------------------
# 2. QEM simplification (reduces triangles/vertices)
# -----------------------------
target_number_of_triangles = 2000  # Adjust for desired simplification
simplified_mesh = mesh.simplify_quadric_decimation(target_number_of_triangles=target_number_of_triangles)
simplified_mesh.compute_vertex_normals()
print(f"Simplified mesh vertices: {len(simplified_mesh.vertices)}")
print(f"Simplified mesh triangles: {len(simplified_mesh.triangles)}")

# -----------------------------
# 3. Wireframe visualization function
# -----------------------------
def show_mesh_wireframe(mesh, title="Mesh"):
    mesh.compute_vertex_normals()
    vis = o3d.visualization.Visualizer()
    vis.create_window(window_name=title)
    vis.add_geometry(mesh)

    opt = vis.get_render_option()
    opt.mesh_show_wireframe = True
    opt.mesh_show_back_face = True
    opt.line_width = 1.5

    vis.run()
    vis.destroy_window()

# -----------------------------
# 4. Render simplified mesh
# -----------------------------
show_mesh_wireframe(simplified_mesh, "Cat Simplified - Quadric Decimation")
