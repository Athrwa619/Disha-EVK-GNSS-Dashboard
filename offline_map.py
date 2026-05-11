import sys
sys.stdout.reconfigure(encoding='utf-8')

import tkintermapview
import os
GOOGLE_SATELLITE = "https://mt0.google.com/vt/lyrs=s&hl=en&x={x}&y={y}&z={z}"
database_name = "offline_map.db"
loader = tkintermapview.OfflineLoader(path=database_name, tile_server=GOOGLE_SATELLITE)
top_left_corner = (17.4592, 78.3640)
bottom_right_corner = (17.4192, 78.4040)

print("Starting download")
loader.save_offline_tiles(top_left_corner, bottom_right_corner, 13, 17)

print("Download Complete.")