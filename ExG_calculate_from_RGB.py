import arcpy, os
from arcpy.sa import *

arcpy.CheckOutExtension("Spatial")

# input folder
arcpy.env.workspace = r"D:\Soybean_process\Soybean_CCR\stitched_images"

# output folder
outFolder = r"D:\Soybean_process\Soybean_CCR\ExG_calculate"

fcs = arcpy.ListRasters("*", "TIF")

for fc in fcs:

    try:
        print("Processing:", fc)

        R = Raster(fc + r"\Band_1")
        G = Raster(fc + r"\Band_2")
        B = Raster(fc + r"\Band_3")

        ExG = 2 * G - R - B

        name = os.path.splitext(fc)[0]

        outRaster = os.path.join(outFolder, "ExG_" + name + ".tif")

        ExG.save(outRaster)

        print("Finished:", outRaster)

    except Exception as e:
        print("Error processing:", fc)
        print(e)