import os
from qgis.core import QgsProject, QgsLayerDefinition, QgsGeometry

# 1. SETUP: Path to your QLR file
qlr_path = r"C:\Users\YESUNEH\Downloads\update yesu.qlr"

if not os.path.exists(qlr_path):
    print("Error: QLR file not found.")
else:
    # Load the layer definition 
    QgsLayerDefinition.loadLayerDefinition(qlr_path, QgsProject.instance(), QgsProject.instance().layerTreeRoot())
    layers = QgsProject.instance().mapLayers().values()

    print("--- ASTU Data Validation Report ---")

    for layer in layers:
        if layer.type() == 0:  # Only process vector layers [cite: 20]
            invalid_count = 0
            for feature in layer.getFeatures():
                geom = feature.geometry()
                
                # Check for null geometry first to avoid crashes
                if geom.isNull():
                    continue
                
                # Correct validity check for PyQGIS 
                if not geom.isGeosValid():
                    invalid_count += 1
            
            print(f"Layer: {layer.name()} | Invalid Geometries: {invalid_count}")