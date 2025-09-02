import pandas as pd
import folium
from folium import plugins
import numpy as np

def plot_transport_points():
    """
    Read the CSV file and plot all transport points on an interactive map
    """
    print("Reading CSV file...")
    
    # Read the CSV file
    df = pd.read_csv('csv/TransportMasterProxy-2025-09-02.csv')
    
    print(f"Loaded {len(df)} transport points")
    print(f"Columns: {list(df.columns)}")
    
    # Check for missing coordinates
    valid_coords = df.dropna(subset=['latitude', 'longitude'])
    print(f"Points with valid coordinates: {len(valid_coords)}")
    
    if len(valid_coords) == 0:
        print("No valid coordinates found!")
        return
    
    # Calculate center point for the map
    center_lat = valid_coords['latitude'].mean()
    center_lon = valid_coords['longitude'].mean()
    
    print(f"Map center: {center_lat:.6f}, {center_lon:.6f}")
    
    # Create the map with white theme
    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=10,
        tiles='CartoDB positron'  # Clean white background
    )
    
    # Add different tile layers with white theme options
    folium.TileLayer('CartoDB positron', name='White Theme').add_to(m)
    folium.TileLayer('CartoDB positron_no_labels', name='White (No Labels)').add_to(m)
    folium.TileLayer('OpenStreetMap', name='Standard').add_to(m)
    folium.TileLayer('CartoDB dark_matter', name='Dark Theme').add_to(m)
    
    # Create feature groups for different types of points
    transport_points = folium.FeatureGroup(name="Transport Points")
    
    # Add markers for each point
    for idx, row in valid_coords.iterrows():
        # Create popup text
        popup_text = f"""
        <b>User ID:</b> {row['user']}<br>
        <b>Bus No:</b> {row['bus_no'] if pd.notna(row['bus_no']) else 'N/A'}<br>
        <b>Boarding Point:</b> {row['boarding_point_name'] if pd.notna(row['boarding_point_name']) else 'N/A'}<br>
        <b>Pincode:</b> {row['pincode'] if pd.notna(row['pincode']) else 'N/A'}<br>
        <b>Address:</b> {row['address'] if pd.notna(row['address']) else 'N/A'}
        """
        
        # Add marker with white theme styling
        folium.CircleMarker(
            location=[row['latitude'], row['longitude']],
            radius=4,
            popup=folium.Popup(popup_text, max_width=300),
            color='#2E86AB',  # Blue color for better contrast on white
            weight=2,
            fill=True,
            fillColor='#2E86AB',
            fillOpacity=0.8
        ).add_to(transport_points)
    
    # Add feature group to map
    transport_points.add_to(m)
    
    # Add layer control
    folium.LayerControl().add_to(m)
    
    # Add a heatmap for density visualization
    heat_data = [[row['latitude'], row['longitude']] for idx, row in valid_coords.iterrows()]
    plugins.HeatMap(heat_data, name="Density Heatmap").add_to(m)
    
    # Add fullscreen button
    plugins.Fullscreen().add_to(m)
    
    # Add measure control
    plugins.MeasureControl().add_to(m)
    
    # Save the map
    output_file = 'transport_route_map.html'
    m.save(output_file)
    
    print(f"Map saved as '{output_file}'")
    print(f"Open the file in your web browser to view the interactive map")
    
    # Print some statistics
    print("\n=== Statistics ===")
    print(f"Total points: {len(df)}")
    print(f"Valid coordinates: {len(valid_coords)}")
    print(f"Latitude range: {valid_coords['latitude'].min():.6f} to {valid_coords['latitude'].max():.6f}")
    print(f"Longitude range: {valid_coords['longitude'].min():.6f} to {valid_coords['longitude'].max():.6f}")
    
    # Check for unique pincodes
    unique_pincodes = valid_coords['pincode'].nunique()
    print(f"Unique pincodes: {unique_pincodes}")
    
    return m

if __name__ == "__main__":
    plot_transport_points()
