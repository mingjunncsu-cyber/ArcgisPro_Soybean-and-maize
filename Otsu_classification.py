import arcpy, os
import numpy as np

arcpy.env.workspace = r"D:\Soybean_process\Soybean_CCR\ExG_clip"
outFolder = r"D:\Soybean_process\Soybean_CCR\Otsu_classification"

fcs = arcpy.ListRasters("*", "TIF")

for fc in fcs:
    try:
        print("Processing:", fc)

        raster = arcpy.Raster(fc)

        arr = arcpy.RasterToNumPyArray(raster, nodata_to_value=np.nan)

        valid = arr[~np.isnan(arr)]

        hist, bin_edges = np.histogram(valid, bins=256)
        hist = hist.astype(float)

        prob = hist / hist.sum()
        cum_prob = np.cumsum(prob)
        cum_mean = np.cumsum(prob * np.arange(256))
        global_mean = cum_mean[-1]

        between_var = (global_mean * cum_prob - cum_mean) ** 2 / (cum_prob * (1 - cum_prob) + 1e-10)
        threshold_index = np.argmax(between_var)

        threshold = bin_edges[threshold_index]

        print("Otsu threshold:", threshold)

        class_arr = np.where(arr > threshold, 1, 0)
        class_arr[np.isnan(arr)] = 0

        lower_left = arcpy.Point(raster.extent.XMin, raster.extent.YMin)
        cell_size_x = raster.meanCellWidth
        cell_size_y = raster.meanCellHeight

        outRaster = arcpy.NumPyArrayToRaster(class_arr, lower_left, cell_size_x, cell_size_y)
        arcpy.DefineProjection_management(outRaster, raster.spatialReference)

        name = os.path.splitext(fc)[0]
        outPath = os.path.join(outFolder, "Otsu_" + name + ".tif")
        outRaster.save(outPath)

        print("Finished:", outPath)

    except Exception as e:
        print("Error processing:", fc)
        print(e)