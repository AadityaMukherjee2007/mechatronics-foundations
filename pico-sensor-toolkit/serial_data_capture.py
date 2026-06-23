import serial

ser = serial.Serial('/dev/ttyACM0', 115200, timeout=1)

with open ('sensor_data.csv', '+a') as file:
    try:
        while True:
            data = ser.readline().decode('utf-8').strip()
            
            if data:
                print(data)
                file.write(data + "\n")
                file.flush()
    except KeyboardInterrupt:
        print("Existing...")
