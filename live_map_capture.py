import tkinter as tk
import tkintermapview
import serial
import pynmea2
import threading
from datetime import datetime, date, timedelta
from PIL import ImageGrab  

COM_PORT = 'COM4'
BAUD_RATE = 115200

root = tk.Tk()
root.title("Live GNSS Tracker & Reporter (Offline Mode)")
root.geometry("1100x700")

sidebar = tk.Frame(root, width=250, bg="#1e1e1e", padx=20, pady=20)
sidebar.pack(side="left", fill="y")

tk.Label(sidebar, text="SYSTEM STATUS", fg="#3498db", bg="#1e1e1e", font=("Arial", 14, "bold")).pack(pady=10)

status_label = tk.Label(sidebar, text="Checking Hardware...", fg="orange", bg="#1e1e1e", font=("Arial", 10))
status_label.pack(pady=5)

sat_label = tk.Label(sidebar, text="Sats: 00", fg="#f1c40f", bg="#1e1e1e", font=("Arial", 12, "bold"))
sat_label.pack(pady=10)

ist_label = tk.Label(sidebar, text="Time: --:--:--", fg="white", bg="#1e1e1e", font=("Arial", 11))
ist_label.pack(pady=5)

lat_val = tk.StringVar(value="Lat: --")
tk.Label(sidebar, textvariable=lat_val, fg="white", bg="#1e1e1e", font=("Arial", 10)).pack(pady=2)

lon_val = tk.StringVar(value="Lon: --")
tk.Label(sidebar, textvariable=lon_val, fg="white", bg="#1e1e1e", font=("Arial", 10)).pack(pady=2)

def generate_report():
    status_label.config(text="Capturing Report...", fg="#f1c40f")
    root.update() 
    
    try:
        x0 = map_widget.winfo_rootx()
        y0 = map_widget.winfo_rooty()
        
        x1 = x0 + map_widget.winfo_width()
        y1 = y0 + map_widget.winfo_height()
        
        screenshot = ImageGrab.grab(bbox=(x0, y0, x1, y1))
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"LocationReport_{timestamp}.jpg"
        
        screenshot.convert("RGB").save(filename)
        
        status_label.config(text=f"Report Saved!", fg="#2ecc71")
        print(f"SUCCESS: Captured live map and saved to {filename}")
        
    except Exception as e:
        status_label.config(text="Capture Failed", fg="#e74c3c")
        print(f"Error saving report: {e}")

report_btn = tk.Button(sidebar, text="📸 Capture Image", command=generate_report, 
                       bg="#e67e22", fg="white", font=("Arial", 10, "bold"), pady=5)
report_btn.pack(side="bottom", fill="x", pady=20)

map_widget = tkintermapview.TkinterMapView(root, corner_radius=0, database_path="offline_map.db")
map_widget.pack(side="right", fill="both", expand=True)

map_widget.set_tile_server("https://mt0.google.com/vt/lyrs=s&hl=en&x={x}&y={y}&z={z}", max_zoom=22)

map_widget.set_position(17.4392, 78.3840) 
map_widget.set_zoom(17)
marker = map_widget.set_marker(17.4392, 78.3840, text="Waiting for Fix...")

def data_listener():
    camera_centered = False 
    
    try:
        ser = serial.Serial(COM_PORT, baudrate=BAUD_RATE, timeout=1)
        while True:
            raw_line = ser.readline().decode('ascii', errors='replace').strip()
            if raw_line.startswith('$GPGGA'):
                try:
                    parsed = pynmea2.parse(raw_line)
                    sat_label.config(text=f"Sats: {parsed.num_sats}")

                    if parsed.gps_qual > 0:
                        lat, lon = float(parsed.latitude), float(parsed.longitude)
                        
                        lat_val.set(f"Lat: {lat:.6f}")
                        lon_val.set(f"Lon: {lon:.6f}")
                        ist_label.config(text=f"Time: {(datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime('%H:%M:%S')} IST")
                        status_label.config(text="3D LOCK ACTIVE", fg="#2ecc71")
                        
                        marker.set_position(lat, lon)
                        marker.set_text(f"Live: {lat:.5f}, {lon:.5f}")
                        
                        if not camera_centered:
                            map_widget.set_position(lat, lon) 
                            camera_centered = True 
                            
                    else:
                        status_label.config(text="Searching for Satellites...", fg="orange")
                except:
                    pass
    except Exception as e:
        status_label.config(text="COM Port Error!", fg="#e74c3c")

threading.Thread(target=data_listener, daemon=True).start()

root.mainloop()