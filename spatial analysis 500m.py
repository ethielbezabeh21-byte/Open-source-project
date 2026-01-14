import os
from qgis.core import QgsProject, QgsLayerDefinition, QgsGeometry
import processing

# 1. SETUP: Path to your QLR file
qlr_path = r"C:\Users\YESUNEH\Downloads\update yesu.qlr"

if not os.path.exists(qlr_path):
    print(f"Error: QLR file not found at {qlr_path}")
else:
    # 2. LOAD: Load the layer definition into the project
    # This automatically brings in your ATM, Road, and Dorm layers
    QgsLayerDefinition.loadLayerDefinition(qlr_path, QgsProject.instance(), QgsProject.instance().layerTreeRoot())
    
    # 3. ANALYSIS: Buffer Analysis (Objective: Proximity Search)
    # We will search for a layer named 'Web_Mapping — ATM' (from your QLR)
    target_layer_name = "Web_Mapping — ATM"
    layers = QgsProject.instance().mapLayersByName(target_layer_name)
    
    if not layers:
        print(f"Error: Layer '{target_layer_name}' not found in the loaded QLR.")
    else:
        print(f"Starting Proximity Analysis on: {target_layer_name}")
        target_layer = layers[0]
        
        # Define the Buffer Parameters
        # This fulfills the 'nearest facility within 500m' objective
        params = {
            'INPUT': target_layer,
            'DISTANCE': 500,     # 500 meters
            'SEGMENTS': 8,       # Smoothness of the circle
            'END_CAP_STYLE': 0,  # Round
            'JOIN_STYLE': 0,     # Round
            'MITER_LIMIT': 2,
            'DISSOLVE': False,   # Keep individual buffers per point
            'OUTPUT': 'memory:ASTU_500m_Proximity'
        }
        
        # Run the 'Buffer' algorithm
        result = processing.run("native:buffer", params)
        
        # Add the result to the map
        QgsProject.instance().addMapLayer(result['OUTPUT'])
        print("Success: Spatial Analysis complete. 500m Buffer layer added.")

# 4. Refresh Canvas
iface.mapCanvas().refresh()