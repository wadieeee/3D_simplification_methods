import open3d as o3d

# -----------------------------
# 1. Load the OBJ file
# -----------------------------
mesh = o3d.io.read_triangle_mesh("cat.obj")

# -----------------------------
# 2. Print number of vertices
# -----------------------------
num_vertices = len(mesh.vertices)
print(f"The mesh has {num_vertices} vertices.")

# -----------------------------
# 3. Simple wireframe display
# -----------------------------
def show_mesh_wireframe(mesh, title="Mesh"):
    mesh.compute_vertex_normals()

    vis = o3d.visualization.Visualizer()
    vis.create_window(window_name=title)

    vis.add_geometry(mesh)

    opt = vis.get_render_option()
    opt.mesh_show_wireframe = True        # Show triangles as wireframe
    opt.mesh_show_back_face = True
    opt.line_width = 1.5

    vis.run()
    vis.destroy_window()

# Call the function
show_mesh_wireframe(mesh, "Cat Wireframe")
