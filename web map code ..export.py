<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ASTU Web GIS Facility Management</title>
    
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    
    <style>
        body { margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, sans-serif; }
        #map { height: 100vh; width: 100%; }
        
        /* Search Box Styling */
        .search-panel {
            position: absolute; top: 20px; left: 60px; z-index: 1000;
            background: white; padding: 15px; border-radius: 8px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        }
        input { padding: 8px; border: 1px solid #ccc; border-radius: 4px; width: 220px; }
        button { padding: 8px 12px; background: #003366; color: white; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #0055aa; }

        /* Legend Styling */
        .legend {
            background: white; padding: 10px; line-height: 18px; color: #333;
            box-shadow: 0 0 15px rgba(0,0,0,0.2); border-radius: 5px;
        }
        .legend i { width: 18px; height: 18px; float: left; margin-right: 8px; opacity: 0.8; }
    </style>
</head>
<body>

<div class="search-panel">
    <strong>ASTU Facility Search</strong><br><br>
    <input type="text" id="searchInput" placeholder="Enter Building Name (e.g. Block 50)">
    <button onclick="searchFacility()">Search</button>
</div>

<div id="map"></div>

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

<script>
    // 1. Initialize the Map (Centered on Adama/ASTU)
    const map = L.map('map').setView([8.563, 39.291], 16);

    // 2. Add OpenStreetMap Base Layer
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(map);

    // 3. Custom Symbology (Objective: Color-code by building type)
    function styleFacility(feature) {
        const type = feature.properties.type ? feature.properties.type.toLowerCase() : "";
        if (type.includes('dorm')) return { color: "#2E8B57", fillColor: "#3CB371", fillOpacity: 0.7, weight: 2 };
        if (type.includes('college')) return { color: "#FF4500", fillColor: "#FF