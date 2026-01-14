from qgis.PyQt.QtWidgets import QDockWidget, QPushButton, QVBoxLayout, QWidget, QFileDialog
from qgis.utils import iface
import os

class WebInterfaceTool(QDockWidget):
    def __init__(self):
        super().__init__("Web Export Interface")
        self.container = QWidget()
        self.layout = QVBoxLayout()
        
        # UI Elements
        self.btn_export = QPushButton("Export Current View to HTML")
        self.btn_export.clicked.connect(self.run_export)
        
        self.layout.addWidget(self.btn_export)
        self.container.setLayout(self.layout)
        self.setWidget(self.container)

    def run_export(self):
        # Basic logic to "simulate" a web interface export
        path = QFileDialog.getExistingDirectory(None, "Select Export Folder")
        if path:
            index_file = os.path.join(path, "index.html")
            with open(index_file, "w") as f:
                f.write(f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <title>QGIS Web Export</title>
                    <link rel="stylesheet" href="https://unpkg.com/leaflet/dist/leaflet.css" />
                    <script src="https://unpkg.com/leaflet/dist/leaflet.js"></script>
                    <style>#map {{ height: 100vh; }}</style>
                </head>
                <body>
                    <div id="map"></div>
                    <script>
                        var map = L.map('map').setView([0, 0], 2);
                        L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png').addTo(map);
                    </script>
                </body>
                </html>
                """)
            iface.messageBar().pushMessage("Success", f"Web interface created at {index_file}", level=0)

# Initialize and add to QGIS UI
dock = WebInterfaceTool()
iface.addDockWidget(Qt.RightDockWidgetArea, dock)