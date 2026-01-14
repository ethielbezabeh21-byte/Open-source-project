from qgis.core import QgsProject, QgsLayerDefinition
from qgis.gui import QgsMessageBar
from PyQt5.QtWidgets import QInputDialog

# 1. Configuration: Path to your QLR
qlr_path = r"C:\Users\YESUNEH\Downloads\update yesu.qlr"

# 2. Ensure the QLR layers are loaded
if not QgsProject.instance().mapLayersByName("Web_Mapping — dorm"):
    QgsLayerDefinition.loadLayerDefinition(qlr_path, QgsProject.instance(), QgsProject.instance().layerTreeRoot())

# 3. Create a User Input Dialog (User-Defined Query)
search_term, ok = QInputDialog.getText(None, "ASTU Facility Search", "Enter Building/Dorm Name:")

if ok and search_term:
    found = False
    # Get all vector layers loaded from the QLR
    layers = QgsProject.instance().mapLayers().values()
    
    for layer in layers:
        if layer.type() == 0:  # Vector layer
            # Build the query string (Field 'Name' comes from your abel.dbf/Mohammed.gpkg)
            expression = f"\"Name\" ILIKE '%{search_term}%'"
            features = layer.getFeatures(expression)
            
            # Process results
            selection_ids = []
            for feature in features:
                selection_ids.append(feature.id())
            
            if selection_ids:
                # Select the feature and zoom to it
                layer.selectByIds(selection_ids)
                iface.mapCanvas().setExtent(layer.boundingBoxOfSelected())
                iface.mapCanvas().refresh()
                
                iface.messageBar().pushMessage("Success", f"Found {len(selection_ids)} facility in {layer.name()}", level=gis.gui.QgsMessageBar.Success)
                found = True
                break # Stop searching other layers once found
                
    if not found:
        iface.messageBar().pushMessage("Not Found", "No building matches that name.", level=gis.gui.QgsMessageBar.Warning)