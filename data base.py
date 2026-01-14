import processing
from qgis.core import QgsProject

# 1. SETUP: Define your project path and PostGIS connection
# The connection name must already be configured in your QGIS Browser
project_path = r"C:\Users\YESUNEH\Downloads\web map yesuneh.qgz"
db_connection = 'ASTU_Campus_DB' 

# 2. LOAD: Open the existing ASTU project
project = QgsProject.instance()
if not project.read(project_path):
    print(f"Error: Could not read project at {project_path}")
else:
    layers = project.mapLayers().values()
    print(f"--- Starting Migration for {len(layers)} Layers ---")

    # 3. INTEGRATE: Move each vector layer to the spatial database
    for layer in layers:
        if layer.type() == 0:  # Check if it is a Vector Layer [cite: 10]
            print(f"Migrating: {layer.name()}")
            
            # Sanitize table name (no spaces, lowercase)
            table_name = layer.name().replace(" ", "_").lower()
            
            params = {
                'INPUT': layer,
                'CONNECTION': db_connection,
                'SCHEMA': 'public',
                'TABLE': table_name,
                'PRIMARY_KEY': 'id',
                'GEOMETRY_COLUMN': 'geom',
                'OVERWRITE': True,
                'CREATE_INDICES': True
            }
            
            try:
                # Use the native PostGIS import algorithm
                processing.run("native:importintopostgis", params)
                print(f"Success: {layer.name()} is now in the spatial database.")
            except Exception as e:
                print(f"Migration failed for {layer.name()}: {str(e)}")

print("--- Database Integration Complete ---")