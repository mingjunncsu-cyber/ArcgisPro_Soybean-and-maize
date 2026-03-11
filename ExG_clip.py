import arcpy, os

arcpy.env.workspace = r"D:\Soybean_process\Soybean_CCR\ExG_calculate"

clip_shp = r"D:\Soybean_process\Soybean_CCR\plot_boundary.shp"
outFolder = r"D:\Soybean_process\Soybean_CCR\ExG_clip"

fcs = arcpy.ListRasters("*", "TIF")

for fc in fcs:
    try:
        print("Clipping:", fc)

        name = os.path.splitext(fc)[0]
        outRaster = os.path.join(outFolder, "clip_" + name + ".tif")

        arcpy.management.Clip(
            fc,
            "#",
            outRaster,
            clip_shp,
            "#",
            "ClippingGeometry"
        )

        print("Finished:", outRaster)

    except Exception as e:
        print("Error:", fc)
        print(e)