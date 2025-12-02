import open3d as o3d
import numpy as np

# -----------------------------
# 1. Load the mesh
# -----------------------------
mesh = o3d.io.read_triangle_mesh("cat.obj")
mesh.compute_vertex_normals()
vertices = np.asarray(mesh.vertices)
triangles = np.asarray(mesh.triangles)
print(f"Original vertices: {len(vertices)}, triangles: {len(triangles)}")

# -----------------------------
# 2. Half-edge collapse helper functions
# -----------------------------
def collapse_shortest_edge(vertices, triangles):
    """
    Collapse the shortest edge by merging its two vertices.
    Returns updated vertices and triangles.
    """
    # Build all edges
    edges = {}
    for tri in triangles:
        for i in range(3):
            a, b = sorted([tri[i], tri[(i+1)%3]])
            edges[(a, b)] = np.linalg.norm(vertices[a] - vertices[b])
    
    # Find shortest edge
    shortest_edge = min(edges, key=edges.get)
    v1, v2 = shortest_edge
    
    # Merge v2 into v1
    vertices[v1] = (vertices[v1] + vertices[v2]) / 2
    
    # Update triangles: replace v2 with v1
    triangles[triangles == v2] = v1
    
    # Remove degenerate triangles (two or more identical vertices)
    mask = np.all([
        triangles[:,0] != triangles[:,1],
        triangles[:,1] != triangles[:,2],
        triangles[:,2] != triangles[:,0]
    ], axis=0)
    triangles = triangles[mask]
    
    return vertices, triangles

# -----------------------------
# 3. Iterative half-edge collapse
# -----------------------------
target_vertices = 500  # desired number of vertices
vertices_copy = vertices.copy()
triangles_copy = triangles.copy()

while len(np.unique(triangles_copy)) > target_vertices:
    vertices_copy, triangles_copy = collapse_shortest_edge(vertices_copy, triangles_copy)

print(f"Simplified vertices: {len(np.unique(triangles_copy))}, triangles: {len(triangles_copy)}")

# -----------------------------
# 4. Create simplified mesh
# -----------------------------
simplified_mesh = o3d.geometry.TriangleMesh()
simplified_mesh.vertices = o3d.utility.Vector3dVector(vertices_copy)
simplified_mesh.triangles = o3d.utility.Vector3iVector(triangles_copy)
simplified_mesh.compute_vertex_normals()

# -----------------------------
# 5. Wireframe visualization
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

show_mesh_wireframe(simplified_mesh, "Cat Simplified - Half Edge Collapse")
