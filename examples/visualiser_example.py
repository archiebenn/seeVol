# Copyright (c) 2026 Archie Benn
#
# This software is licensed under the MIT License.
# See the LICENSE file in the project root for the full license text.
#
# visualiser_example.py - Runs example seeVol visualisations for binary 3D volumes

import numpy as np
import seevol

# create example NumPy volume with excavate_tunnels() function
example_nest = seevol.excavate_tunnels(
    size=225, n_steps=500, seed=143, branch_prob=1e-3, radius=2
)

# visibility scores example on full volume (Amanatides & Woo algorithm)
seevol.visibility_vis(example_nest, view_type="mip", verbose=True)

# Convert to only surface voxels for spatial analysis
example_nest_surface = seevol.get_voxel_surface(example_nest)
open_coords = np.argwhere(example_nest_surface == 0)

# All voxel distances from start voxel (x0, y0, z0)  
x0, y0, z0 = open_coords[2000] 
seevol.bfs_all_vis(example_nest_surface, x0=x0, y0=y0, z0=z0)

# Shortest path between two voxels (BFS algorithm)
x0, y0, z0 = open_coords[1000]
x1, y1, z1 = open_coords[90000]
seevol.bfs_shortest_vis(example_nest, x0=x0, y0=y0, z0=z0, x1=x1, y1=y1, z1=z1)

# extract surfaces (WIP - TODO)
seevol.extract_mesh(example_nest)