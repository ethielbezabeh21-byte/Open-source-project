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
    QgsLayerDefinition.loadLayerDefinition(qlr_path, QgsProject.instance(), QgsProject.instance().layerTreeRoot())
    
    # 3. SYMBOLOGY: Customize based on building type 
    # We target the layer loaded from your QLR (adjust name if different in your QGIS)
    layers = QgsProject.instance().mapLayersByName("Web_Mapping — dorm")
    
    if layers:
        layer = layers[0]
        
        # Define categories: (Value in Attribute Table, Color, Legend Label)
        # These values align with the ASTU Case Study requirements 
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
        
        # Apply the categorized renderer to the 'function' or 'type' field [cite: 22, 23]
        # Replace 'function' with the actual field name in your data (e.g., 'Name' or 'Type')
        renderer = QgsCategorizedSymbolRenderer('function', categories)
        layer.setRenderer(renderer)
        layer.triggerRepaint()
        print("Symbology: Categorized colors applied successfully.")

        # 4. INTERACTION: Enable HTML Map Tips [cite: 14, 22]
        # This allows users to hover over a building to see its info [cite: 8]
        # Uses fields: Name, Function, and Capacity 
        html_tip = """
        <div style="background-color: white; padding: 10px; border: 1px solid black; border-radius: 5px;">
            <b style="color: #2c3e50; font-size: 14px;">ASTU Facility Info</b><br>
            <hr>
            <b>Name:</b> [% "Name" %]<br>
            <b>Function:</b> [% "function" %]<br>
            <b>Capacity:</b> [% "capacity" %] persons
        </div>
        """
        layer.setMapTipTemplate(html_tip)
        
        print("Interactions: HTML Map Tips enabled. Activate the 'Map Tips' icon in the QGIS toolbar to view.")

    else:
        print("Error: Targeted layer not found in the loaded QLR.")