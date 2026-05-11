import serial
import pynmea2
from datetime import datetime, date, timedelta

COM_PORT = 'COM4'  
BAUD_RATE = 115200

try:
    print(f"Connecting to {COM_PORT}...")
    ser = serial.Serial(COM_PORT, baudrate=BAUD_RATE, timeout=1)
    print("Connected! Waiting for GPS data (IST)...\n")

    while True:
        raw_line = ser.readline().decode('ascii', errors='replace').strip()
        
        if raw_line.startswith('$GPGGA'):
            try:
                parsed = pynmea2.parse(raw_line)
                
                if parsed.gps_qual > 0:
                    # IST Conversion
                    utc_datetime = datetime.combine(date.today(), parsed.timestamp)
                    ist_datetime = utc_datetime + timedelta(hours=5, minutes=30)
                    ist_time_str = ist_datetime.strftime("%H:%M:%S")

                    print("-" * 30)
                    # IF THIS STILL SAYS UTC IN YOUR TERMINAL, THE FILE DID NOT SAVE
                    print(f"Time (IST) : {ist_time_str}")
                    
                    # Force the coordinates into raw numbers to destroy the ? symbol
                    lat_num = float(parsed.latitude)
                    lon_num = float(parsed.longitude)
                    
                    print(f"Latitude   : {lat_num:.6f} N")
                    print(f"Longitude  : {lon_num:.6f} E")
                    print(f"Altitude   : {parsed.altitude} M")
                    print(f"Satellites : {parsed.num_sats}")
                else:
                    print("Searching for satellites...")
                    
            except pynmea2.ParseError:
                pass

except KeyboardInterrupt:
    print("\nScript stopped by user.")
finally:
    if 'ser' in locals() and ser.is_open:
        ser.close()
    