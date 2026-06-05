# GeoS-5M EVK Android Dashboard

A native Android application built in Java that acts as a mobile interface for the GeoS-5M GNSS Evaluation Kit. The app establishes a direct hardware connection via USB OTG to read, buffer, and parse live NMEA satellite data streams in real-time.

## 🚀 Overview
Testing industrial GPS/GNSS hardware usually requires a laptop and complex serial terminal software. This project replaces that bulky setup with a seamless mobile experience. By connecting the GeoS-5M EVK directly to an Android smartphone via an OTG adapter, this app acts as a hardware bridge, translating raw `$GPGGA` radio transmissions into clean, readable geographical coordinates.

## ✨ Key Features
* **Direct USB OTG Communication:** Bypasses standard Android limitations to establish a secure serial connection directly with the EVK's FT2232H microchip.
* **Custom NMEA Parser:** Replaces heavy external libraries with a custom, lightweight Java parsing engine that intercepts raw NMEA strings, extracts the `$GPGGA` sentence, and accurately chops out Latitude, Longitude, and active Satellite counts.
* **Asynchronous Data Handling:** Uses `SerialInputOutputManager.Listener` to push the heavy USB reading tasks to a background thread. This keeps the phone's UI smooth and crash-free while processing high-speed serial data.
* **Smart Time Conversion:** Automatically captures the raw UTC time from the satellites, processes the math and rollover logic, and formats it into local Indian Standard Time (IST) on the screen.
* **Hardware Lifecycle Management:** Built-in safeguards that instantly detect when the USB is yanked out and gracefully close the ports, preventing the standard "dead link" Android crash.
* **Smart Device Routing:** Includes a custom XML device filter that intercepts Android's tendency to mistake dual-channel serial chips for Ethernet adapters, forcing the OS to recognize the EVK correctly.

## 🧰 Tech Stack & Hardware
* **Language:** Java
* **IDE:** Android Studio
* **Hardware:** GeoS-5M GNSS Evaluation Kit (with active antenna)
* **Connectivity:** USB On-The-Go (OTG)
* **Libraries:** `usb-serial-for-android`

## 🧠 How the Architecture Works
1. **The Handshake:** When the EVK is plugged in, the `AndroidManifest` catches the specific Vendor/Product ID (1027:24577/24592) and requests user permission to access the hardware.
2. **The Buffer:** Data arrives from the USB in shattered chunks. The app throws these chunks into a `StringBuilder` bucket, waiting until it sees a standard "Enter Key" (`\n`) to signal a complete radio sentence.
3. **The Extraction:** The completed string is checked. If it is a `$GPGGA` sentence, it is chopped into an array. The app extracts specific indexes (Time, Lat, Lon, Satellites) and formats them.
4. **The UI Push:** The background thread uses `runOnUiThread` to safely push the extracted coordinates to the main screen.

## 📥 Installation & Testing
*Note: This application requires physical hardware to function. It cannot be tested on an Android Emulator.*

1. Clone this repository to your local machine.
2. Open the project in Android Studio and sync the Gradle files.
3. Build the APK and install it on a physical Android phone.
4. Connect the GeoS-5M EVK to the phone using a USB OTG adapter.
5. When prompted, grant the app permission to access the USB device.
