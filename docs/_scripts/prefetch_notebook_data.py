"""Download the TIFF image that ``getting_started/open_images.md`` opens.

The Makefile target ``prefetch-notebooks`` runs this script before the builds
that execute the notebooks. pooch stores the file in its default OS cache
directory.
"""

import pooch

# The notebook names another URL, but it calls pooch.retrieve with the same
# fname, known_hash, and default path. pooch finds this file there and does
# not download it again.
pooch.retrieve(
    url='https://data.napari.dev/5-2b_01_wt_Dprotein555-TL_003_rawmp.tif',
    known_hash='5b43ed0269eaa1eebf4c48079270a30e6cc40e87f20cc36c1b3d5a07c51c7b20',
    fname='5-2b_01_wt_Dprotein555-TL_003_rawmp.tif',
)
