# Copyright (c) 2026 Archie Benn
#
# This software is licensed under the MIT License.
# See the LICENSE file in the project root for the full license text.
#
# helpers.py - Small helper functions to be used alongside seeVol

from scipy import ndimage
import numpy as np

def binary_swap(vol):
    """
    Inverts a binary NumPy 0/1 volume for easy conversion.
    """

    # Source - https://stackoverflow.com/a/56594688
    # Posted by yatu, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-11-26, License - CC BY-SA 4.0
    # with bitwise XOR operator (^): 1^1 = 0, 0^1 = 1, so can be used to swap 1 <-> 0 easily
    vol_swapped = np.where((vol == 0) | (vol == 1), vol ^ 1, vol)
    return vol_swapped


# TODO make function to extract only the surface voxels of a volume (non-interior) 
# idea is to only keep 0 (excavated) elements/voxels in the array which are neighbours to a 1, implying that it is a boundary  
def get_voxel_surface(vol):

    # binary erosion
    #vol_eroded = ndimage.binary_erosion(vol).astype(vol.dtype)

    # first, need to pad the full volume with a 'layer' of 1s
    # stops out of bounds error with comparison below
    vol_pad = np.pad(vol, pad_width=1, constant_values=1)

    # shift each axis one-by-one in each 6 directions by 1 element and keep others the same as original array
    nb_x = vol_pad[2:, 1:-1, 1:-1] # axis 0+
    nb_neg_x = vol_pad[:-2,1:-1,1:-1] # axis 0-
    nb_y = vol_pad[1:-1,2:,1:-1] # axis 1+
    nb_neg_y = vol_pad[1:-1,:-2,1:-1] # axis 1-
    nb_z = vol_pad[1:-1,1:-1,2:] # axis 2+
    nb_neg_z = vol_pad[1:-1,1:-1,:-2] # axis 2-

    # gets voxels/elements only where the following condition is true (voxel = 0 but at least one neighbour is a 1)
    surface = (vol == 0) & ((nb_x == 1) | (nb_neg_x == 1) | (nb_y == 1) | (nb_neg_y == 1) | (nb_z == 1) | (nb_neg_z ==1))

    # surfaces = True/False positions - need to apply back to original volume
    filtered = vol.copy()
    # so now all voxels apart from the surface voxels = 1
    filtered[(vol == 0) & ~surface] = 1
    return filtered


