import os
from qgis.core import (QgsProject, QgsLayerDefinition, QgsSymbol, 
                       QgsRendererCategory, QgsCategorizedSymbolRenderer)
from PyQt5.QtGui import QColor

# 1. SETUP: Path to your QLR file
qlr_path = r"C:\Users\YESUNEH\Downloads\update yesu.qlr"

# 2. LOAD: Load the layer definition
if not os.path.exists(qlr_path):
    print(f"Error: File not found at {qlr_path}")
else:
    # Clear previous layers to avoid confusion (Optional)
    # QgsProject.instance().removeAllMapLayers() 
    
    QgsLayerDefinition.loadLayerDefinition(qlr_path, QgsProject.instance(), QgsProject.instance().layerTreeRoot())
    
    # 3. DYNAMIC LAYER TARGETING
    # Instead of a hardcoded name, we look for any vector layer added by the QLR
    layers = QgsProject.instance().mapLayers().values()
    
    customized_count = 0
    for layer in layers:
        # Check if it's a vector layer and likely a building/dorm (Polygon)
        if layer.type() == 0 and layer.geometryType() == 2:
            
            # --- CUSTOM SYMBOLOGY ---
            # Define categories based on 'function' or 'type' as per Case Study
            # We use a field named 'function' or 'Name' based on common ASTU data structures
            field_name = 'function' if layer.fields().indexFromName('function') != -1 else 'Name'
            
            symbology_list = [
                ('academic', '#e67e22', 'Academic Building'),
                ('administrative', '#3498db', 'Administrative'),
                ('residential', '#2ecc71', 'Residential'),
            ]
            
            categories = []
            for value, color, label in symbology_list:
                symbol = QgsSymbol.defaultSymbol(layer.geometryType())
                symbol.setColor(QColor(color))
                symbol.setOpacity(0.8)
                category = QgsRendererCategory(value, symbol, label)
                categories.append(category)
            
            renderer = QgsCategorizedSymbolRenderer(field_name, categories)
            layer.setRenderer(renderer)
            
            # --- USER INTERACTION: HTML MAP TIPS ---
            # Fulfills objective: interactively explore campus buildings
            html_tip = f"""
            <div style="background-color: #f8f9fa; padding: 10px; border: 2px solid #2c3e50; border-radius: 8px;">
                <b style="color: #003366; font-size: 14px;">ASTU Facility Details</b><br>
                <hr>
                <b>Name:</b> [% "Name" %]<br>
                <b>Function:</b> [% "{field_name}" %]<br>
                <b>Capacity:</b> [% "capacity" %] persons
            </div>
            """
            layer.setMapTipTemplate(html_tip)
            
            layer.triggerRepaint()
            customized_count += 1
            print(f"Success: Customized layer '{layer.name()}' using field '{field_name}'")