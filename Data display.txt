from qgis.core import QgsProject, QgsLayerDefinition

# 1. Define the path to your .qlr file
# Note: Use forward slashes (/) to avoid path errors in Python
qlr_path = "C:/Users/YESUNEH/Downloads/update yesu.qlr"

# 2. Check if the file exists
if not os.path.exists(qlr_path):
    print(f"Error: The file was not found at {qlr_path}")
else:
    # 3. Load the layer definition into the current project
    # This will add all layers and styles defined in the .qlr file
    res = QgsLayerDefinition.loadLayerDefinition(qlr_path, QgsProject.instance(), QgsProject.instance().layerTreeRoot())
    
    if res:
        print(f"Success: Layer definition '{qlr_path}' loaded successfully.")
    else:
        print("Error: Failed to load the layer definition. Check if the source data paths inside the .qlr are valid.")