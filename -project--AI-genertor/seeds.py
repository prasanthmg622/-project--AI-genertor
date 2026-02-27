from app import app
from models import db, Sensor, Template, User

def seed_sensors():
    sensors = [
        # Environmental Sensors
        {"name": "Temperature & Humidity", "model": "DHT11", "category": "Environmental", "price_inr": 150, "voltage": "3.3V-5V", "interface": "Digital", "datasheet_url": "https://www.mouser.com/datasheet/2/758/DHT11-Technical-Data-Sheet-Translated-Version-1143054.pdf"},
        {"name": "Temperature & Humidity High Precision", "model": "DHT22", "category": "Environmental", "price_inr": 350, "voltage": "3.3V-5V", "interface": "Digital", "datasheet_url": "https://www.sparkfun.com/datasheets/Sensors/Temperature/DHT22.pdf"},
        {"name": "Soil Moisture Sensor", "model": "FC-28", "category": "Environmental", "price_inr": 120, "voltage": "3.3V-5V", "interface": "Analog/Digital", "datasheet_url": "https://components101.com/sensors/soil-moisture-sensor-module"},
        {"name": "Rain Sensor", "model": "MH-RD", "category": "Environmental", "price_inr": 100, "voltage": "3.3V-5V", "interface": "Analog/Digital", "datasheet_url": "https://components101.com/sensors/rain-sensor-module"},
        {"name": "Barometric Pressure", "model": "BMP180", "category": "Environmental", "price_inr": 250, "voltage": "1.8V-3.6V", "interface": "I2C", "datasheet_url": "https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp180-ds000.pdf"},
        
        # Motion & Position
        {"name": "Ultrasonic Distance", "model": "HC-SR04", "category": "Motion", "price_inr": 180, "voltage": "5V", "interface": "Digital (PWM)", "datasheet_url": "https://www.electroschematics.com/wp-content/uploads/2013/07/HCSR04-datasheet.pdf"},
        {"name": "PIR Motion Sensor", "model": "HC-SR501", "category": "Motion", "price_inr": 150, "voltage": "5V-20V", "interface": "Digital", "datasheet_url": "https://www.mpja.com/download/31227sc.pdf"},
        {"name": "Accelerometer & Gyro", "model": "MPU6050", "category": "Motion", "price_inr": 300, "voltage": "3V-5V", "interface": "I2C", "datasheet_url": "https://invensense.tdk.com/wp-content/uploads/2015/02/MPU-6000-Datasheet1.pdf"},
        
        # Gas & Air Quality
        {"name": "Smoke/Gas Sensor", "model": "MQ-2", "category": "Gas", "price_inr": 200, "voltage": "5V", "interface": "Analog/Digital", "datasheet_url": "https://www.pololu.com/file/0J309/MQ2.pdf"},
        {"name": "Air Quality (CO2/NH3)", "model": "MQ-135", "category": "Gas", "price_inr": 250, "voltage": "5V", "interface": "Analog/Digital", "datasheet_url": "https://www.olimex.com/Products/Components/Sensors/SNS-MQ135/resources/MQ135.pdf"},
        
        # Light & Sound
        {"name": "Light Intensity (LDR)", "model": "LDR Module", "category": "Optical", "price_inr": 50, "voltage": "3.3V-5V", "interface": "Analog/Digital", "datasheet_url": "https://components101.com/sensors/ldr-module-pinout-features-datasheet"},
        {"name": "Sound Sensor", "model": "KY-038", "category": "Acoustic", "price_inr": 120, "voltage": "3.3V-5V", "interface": "Analog/Digital", "datasheet_url": "https://components101.com/sensors/ky-038-sound-sensor-module-pinout-features-datasheet"},
        
        # Others
        {"name": "Pulse / Heart Rate", "model": "PulseSensor", "category": "Biometric", "price_inr": 450, "voltage": "3.3V-5V", "interface": "Analog", "datasheet_url": "https://pulsesensor.com/pages/open-hardware"},
        {"name": "Load Cell (Weight)", "model": "HX711 + 5kg", "category": "Force", "price_inr": 400, "voltage": "2.7V-5V", "interface": "Serial", "datasheet_url": "https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf"},
        {"name": "RFID Reader", "model": "RC522", "category": "Communication", "price_inr": 350, "voltage": "3.3V", "interface": "SPI", "datasheet_url": "https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf"},
    ]
    
    for s_data in sensors:
        if not Sensor.query.filter_by(model=s_data['model']).first():
            sensor = Sensor(**s_data)
            db.session.add(sensor)
    
    db.session.commit()
    print(f"Seeded {len(sensors)} sensors.")

def seed_templates():
    # Update templates to be more engineering-focused
    templates = [
        {"name": "IoT Smart Agriculture", "prompt_suffix": "using soil moisture and DHT sensors with automated irrigation.", "category": "IoT"},
        {"name": "AI Vision Waste Classifier", "prompt_suffix": "using OpenCV to classify garbage and control a robotic separator.", "category": "AI/ML"},
        {"name": "Robotic Fire Extinguisher", "prompt_suffix": "with flame sensors and water pump control.", "category": "Robotics"},
        {"name": "Home Safety System", "prompt_suffix": "with gas leak detection and intruder alerts via SMS.", "category": "Automation"},
        {"name": "Smart Traffic Controller", "prompt_suffix": "using IR sensors to detect vehicle density and manage signal timing.", "category": "Automation"},
        {"name": "IoT Health Monitor", "prompt_suffix": "tracking pulse and temperature with real-time cloud data logging.", "category": "IoT"},
        {"name": "Autonomous Drone Path", "prompt_suffix": "mapping indoor environments using LiDAR and ultrasonic sensors.", "category": "Robotics"},
        {"name": "ML Smart Grid", "prompt_suffix": "predicting electricity demand and managing battery storage in real-time.", "category": "AI/ML"},
        {"name": "Smart Parking System", "prompt_suffix": "using ultrasonic sensors and RFID for automated entry/exit.", "category": "IoT"},
        {"name": "Industrial Safety Node", "prompt_suffix": "monitoring vibration and temperature in heavy machinery to predict failure.", "category": "Embedded Systems"},
        {"name": "AI Personal Tutor", "prompt_suffix": "using NLP to answer student queries for specific college engineering subjects.", "category": "AI/ML"},
        {"name": "Gesture Control Car", "prompt_suffix": "controlling a robotic vehicle using MPU6050 accelerometer and hand gestures.", "category": "Robotics"}
    ]
    
    for t_data in templates:
        if not Template.query.filter_by(name=t_data['name']).first():
            template = Template(**t_data)
            db.session.add(template)
    
    db.session.commit()
    print(f"Seeded {len(templates)} templates.")

def seed_admin():
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', is_admin=True)
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("Seeded admin user (admin/admin123).")

if __name__ == "__main__":
    with app.app_context():
        seed_sensors()
        seed_templates()
        seed_admin()
