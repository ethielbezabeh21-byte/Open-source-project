import os
from qgis.core import QgsProject, QgsLayerDefinition, QgsGeometry

# 1. SETUP: Path to your QLR file
qlr_path = r"C:\Users\YESUNEH\Downloads\update yesu.qlr"

if not os.path.exists(qlr_path):
    print(f"Error: QLR file not found at {qlr_path}")
else:
    # 2. LOAD: Load the layer definition into the project
    QgsLayerDefinition.loadLayerDefinition(qlr_path, QgsProject.instance(), QgsProject.instance().layerTreeRoot())
    
    # 3. VALIDATE: Get all vector layers added by the QLR
    layers = QgsProject.instance().mapLayers().values()
    
    print("--- ASTU Facility Data Validation Report ---")
    
    for layer in layers:
        if layer.type() == 0:  # VectorLayer type
            invalid_geom_count = 0
            null_geom_count = 0
            missing_attr_count = 0
            total_features = layer.featureCount()
            
            for feature in layer.getFeatures():
                geom = feature.geometry()
                
                # Check for Null Geometry
                if geom.isNull():
                    null_geom_count += 1
                    continue
                
                # Check for Invalid Geometry (e.g., self-intersections in building polygons)
                if not geom.isValid():
                    invalid_geom_count += 1
                
                # Check for Missing Attributes (Objective: Querying facility info)
                # Assuming 'Name' is a key field in your ASTU dataset
                if not feature['Name'] or str(feature['Name']).strip() == "NULL":
                    missing_attr_count += 1
            
            # Print Summary for the Layer
            print(f"\nLayer Name: {layer.name()}")
            print(f"Total Features: {total_features}")
            print(f" - Invalid Geometries: {invalid_geom_count}")
            print(f" - Null Geometries: {null_geom_count}")
            print(f" - Features missing 'Name' attribute: {missing_attr_count}")
            
            if invalid_geom_count == 0 and null_geom_count == 0:
                print(" Status: PASSED Validation")
            else:
                print(" Status: FAILED Validation (Requires cleaning)")

    print("\n--- End of Validation Report ---")