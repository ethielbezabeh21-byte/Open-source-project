from qgis.core import QgsProject, QgsDistanceArea, Qgis
from qgis.gui import QgsMessageBar
from PyQt5.QtWidgets import QInputDialog

# 1. Setup Distance Calculation Logic
project = QgsProject.instance()
d = QgsDistanceArea()
d.setEllipsoid(project.ellipsoid())

# 2. USER INPUT: Define Buffer Distance (Objective: User-defined interaction)
buffer_dist, ok = QInputDialog.getDouble(None, "ASTU Spatial Analysis", "Enter Search Radius (meters):", 200.0, 0, 5000, 1)

if ok:
    all_layers = project.mapLayers().values()
    
    # Targeting the specific layer names found in your project
    source_layer = next((l for l in all_layers if "Web_Mapping — Buildings" in l.name()), None)
    target_layer = next((l for l in all_layers if "Web_Mapping — ATM" in l.name()), None)

    if source_layer and target_layer:
        # Get the first feature of the Buildings layer as the reference point
        start_feat = next(source_layer.getFeatures(), None)
        
        if start_feat:
            start_point = start_feat.geometry().centroid().asPoint()
            min_dist = float('inf')
            nearest_feat = None

            # 3. SPATIAL ANALYSIS: Proximity Search
            # Fulfills requirement: "find facilities within a user-defined buffer distance"
            for atm in target_layer.getFeatures():
                target_point = atm.geometry().centroid().asPoint()
                distance = d.measureLine(start_point, target_point)
                
                # Logic: Is it within the buffer and is it the closest?
                if distance <= buffer_dist and distance < min_dist:
                    min_dist = distance
                    nearest_feat = atm

            # 4. OUTPUT RESULTS & INTERACTION
            if nearest_feat:
                dist_m = round(min_dist, 1)
                iface.messageBar().pushMessage("Analysis Success", 
                    f"Nearest ATM found at {dist_m}m (Within {buffer_dist}m buffer).", 
                    level=Qgis.Success)
                
                # Selection and Zooming for visual exploration
                target_layer.selectByIds([nearest_feat.id()])
                iface.mapCanvas().zoomToSelected(target_layer)
            else:
                iface.messageBar().pushMessage("Analysis", 
                    f"No ATM found within {buffer_dist}m radius.", 
                    level=Qgis.Warning)
    else:
        print("Error: Required layers 'Web_Mapping — Buildings' or 'Web_Mapping — ATM' not found.")