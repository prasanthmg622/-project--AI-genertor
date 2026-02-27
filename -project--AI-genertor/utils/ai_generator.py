import os
import json
import requests
from openai import OpenAI
from flask import current_app

def generate_multiple_projects(domain, budget, skill_level, college):
    api_key = current_app.config['OPENAI_API_KEY']
    
    prompt = f"""
    Generate 5 innovative engineering project ideas for a student.
    Domain: {domain}
    Budget: ₹{budget}
    Skill Level: {skill_level}
    College Department: {college}
    
    For each project, provide:
    1. Title: Creative and professional.
    2. Description: 1-2 sentence summary.
    3. Sensors/Hardware: List 3-4 specific sensor models (e.g., DHT22, MQ-135, HC-SR04).
    4. Cost Breakdown: Estimated cost in ₹ for each component and total.
    5. Flask Implementation: 2-3 key routes or database features.
    6. Value Add: Why this is good for a college portfolio.
    7. Wiring Diagram: A short text-based description of connections.
    
    Respond ONLY with a JSON array of 5 objects.
    """

    if api_key.startswith('hf_'):
        headers = {"Authorization": f"Bearer {api_key}"}
        API_URL = "https://api-inference.huggingface.co/models/meta-llama/Meta-Llama-3.1-8B-Instruct"
        payload = {
            "inputs": f"<|begin_of_text|><|start_header_id|>system<|end_header_id|>\nYou are an expert engineering mentor. Respond ONLY with a valid JSON array of 5 project objects.<|eot_id|><|start_header_id|>user<|end_header_id|>\n{prompt}<|eot_id|><|start_header_id|>assistant<|end_header_id|>\n[",
            "parameters": {"max_new_tokens": 2048, "return_full_text": False}
        }
        try:
            response = requests.post(API_URL, headers=headers, json=payload)
            response.raise_for_status()
            content = "[" + response.json()[0]['generated_text']
            if "]" in content:
                content = content[:content.rindex("]")+1]
            data = json.loads(content)
            return data if isinstance(data, list) else [data]
        except Exception as e:
            print(f"HF Direct Error: {e}")
            return get_fallback_projects(domain, budget)
    
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert engineering mentor. Respond only with a JSON array."},
                {"role": "user", "content": prompt}
            ]
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        print(f"OpenAI Client Error: {e}")
        return get_fallback_projects(domain, budget)

def get_fallback_projects(domain, budget):
    all_fallbacks = [
        {
            "title": "Smart Irrigation System",
            "description": "An automated water management system for gardens using soil moisture sensors.",
            "sensors": ["Soil Moisture Sensor", "DHT11", "Water Pump"],
            "cost_breakdown": {"Sensors": 300, "MCU": 500, "Pump": 400, "Total": 1200},
            "flask_features": "Web dashboard to monitor moisture levels.",
            "value_add": "Demonstrates IoT feedback loops.",
            "wiring": "Soil sensor to A0, Pump relay to GPIO 18."
        },
        {
            "title": "AI Waste Classifier",
            "description": "A deep learning model that identifies and sorts waste into recyclable categories.",
            "sensors": ["Pi Camera", "Servo Motor", "Ultrasonic Sensor"],
            "cost_breakdown": {"Camera": 2500, "MCU": 3500, "Servos": 800, "Total": 6800},
            "flask_features": "Real-time classification logs and image preview.",
            "value_add": "Showcases Computer Vision and sustainability.",
            "wiring": "Camera to CSI port, Servo to PWM Pin 12."
        },
        {
            "title": "Smart Health Monitor",
            "description": "Wearable device tracking pulse and body temperature with emergency alerts.",
            "sensors": ["Pulse Sensor", "MLX90614", "Buzzer"],
            "cost_breakdown": {"Pulse": 450, "Temp": 800, "Buzzer": 50, "Total": 1300},
            "flask_features": "Individual patient portal for health history.",
            "value_add": "Medical IoT remains a high-demand field.",
            "wiring": "Pulse to A0, MLX to I2C (SDA/SCL)."
        },
        {
            "title": "Home Security Drone",
            "description": "Autonomous indoor drone that patrols and detects movement during night hours.",
            "sensors": ["PIR Sensor", "Optical Flow", "ESP32-CAM"],
            "cost_breakdown": {"Drone Kit": 5000, "Sensors": 1500, "Battery": 1000, "Total": 7500},
            "flask_features": "Remote control interface and intruder snapshots.",
            "value_add": "Combines robotics with security logic.",
            "wiring": "PIR to D2, ESP32-CAM to Serial."
        },
        {
            "title": "Autonomous Traffic Control",
            "description": "Smart traffic lights that adjust timing based on real-time vehicle density.",
            "sensors": ["IR Sensors (x4)", "LED Matrix", "ESP32"],
            "cost_breakdown": {"IR": 400, "LEDs": 1200, "MCU": 600, "Total": 2200},
            "flask_features": "City-wide traffic flow visualization map.",
            "value_add": "Infrastructure optimization is a key engineering goal.",
            "wiring": "IR sensors to D4-D7, LEDs to SPI."
        },
        {
            "title": "Industrial Boiler Monitor",
            "description": "High-temperature and pressure monitoring for boiler safety in factories.",
            "sensors": ["MAX6675 K-Type", "Pressure Transducer", "LCD 16x2"],
            "cost_breakdown": {"Temp": 600, "Pressure": 1500, "LCD": 300, "Total": 2400},
            "flask_features": "Industrial SCADA-style dashboard.",
            "value_add": "Perfect for Mechanical/Electrical departments.",
            "wiring": "Thermocouple to SPI, Pressure to A1."
        },
        {
            "title": "Smart Parking Assistant",
            "description": "Guidance system for multi-level parking using distance sensors and occupancy displays.",
            "sensors": ["HC-SR04 (x3)", "Servo", "RFID"],
            "cost_breakdown": {"Ultrasonic": 600, "RFID": 400, "MCU": 500, "Total": 1500},
            "flask_features": "Live parking availability mobile web app.",
            "value_add": "Solves real-world urban challenges.",
            "wiring": "HC-SR04 to D2-D7, RFID to SPI."
        },
        {
            "title": "Water Quality Tester",
            "description": "Portable device measuring pH, Turbidity, and TDS levels in water sources.",
            "sensors": ["pH Sensor", "Turbidity Sensor", "TDS Meter"],
            "cost_breakdown": {"pH": 1200, "Turbidity": 900, "TDS": 800, "Total": 2900},
            "flask_features": "Water safety reports generation.",
            "value_add": "Environmental engineering focus.",
            "wiring": "pH to A0, Turbidity to A1, TDS to A2."
        }
    ]
    import random
    return random.sample(all_fallbacks, min(len(all_fallbacks), 5))

def generate_project_code(project_description, project_type=None):
    api_key = current_app.config['OPENAI_API_KEY']
    prompt = f"Generate COMPLETE Flask and Hardware code for: {project_description}. Type: {project_type}. Return JSON mapping paths to content."
    
    if api_key.startswith('hf_'):
        headers = {"Authorization": f"Bearer {api_key}"}
        API_URL = "https://api-inference.huggingface.co/models/meta-llama/Meta-Llama-3.1-8B-Instruct"
        payload = {
            "inputs": f"<|begin_of_text|><|start_header_id|>system<|end_header_id|>\nYou are an expert developer. Respond ONLY with a valid JSON object mapping filenames to code content.<|eot_id|><|start_header_id|>user<|end_header_id|>\n{prompt}<|eot_id|><|start_header_id|>assistant<|end_header_id|>\n{{",
            "parameters": {"max_new_tokens": 2048, "return_full_text": False}
        }
        try:
            response = requests.post(API_URL, headers=headers, json=payload)
            response.raise_for_status()
            content = "{" + response.json()[0]['generated_text']
            if "}" in content:
                content = content[:content.rindex("}")+1]
            return json.loads(content)
        except Exception as e:
            return {"app.py": f"# Error generating code: {e}"}

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert developer. JSON only."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" }
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"app.py": f"# Error: {e}"}
