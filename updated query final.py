from qgis.core import QgsProject, Qgis
from qgis.gui import QgsMessageBar
from PyQt5.QtWidgets import QInputDialog

# 1. Create a User Input Dialog (Objective: User-defined Query) [cite: 13]
search_term, ok = QInputDialog.getText(None, "ASTU Facility Search", "Enter Building Name:")

if ok and search_term:
    found = False
    layers = QgsProject.instance().mapLayers().values()
    
    for layer in layers:
        if layer.type() == 0:  # Vector layer check [cite: 10]
            # Case-insensitive search on 'Name' field [cite: 22]
            expression = f"\"Name\" ILIKE '%{search_term}%'"
            features = layer.getFeatures(expression)
            
            selection_ids = [f.id() for f in features]
            
            if selection_ids:
                layer.selectByIds(selection_ids)
                iface.mapCanvas().setExtent(layer.boundingBoxOfSelected())
                iface.mapCanvas().refresh()
                
                # CORRECTED: Use Qgis.Success (not QgsMessageBar.Success)
                iface.messageBar().pushMessage(
                    "Success", 
                    f"Found {len(selection_ids)} facility in {layer.name()}", 
                    level=Qgis.Success
                )
                found = True
                break 
                
    if not found:
        # CORRECTED: Use Qgis.Warning
        iface.messageBar().pushMessage(
            "Not Found", 
            "No building matches that name.", 
            level=Qgis.Warning
        )