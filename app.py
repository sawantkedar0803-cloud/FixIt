from flask import Flask, render_template, jsonify, request
import random

# Initialize Flask App
app = Flask(__name__)

# --- MOCK DATA GENERATOR ---
LOCATIONS = ['Thane West', 'Thane East', 'Dadar', 'Bandra', 'Kandivali', 'Andheri', 'Ghatkopar', 'Mulund', 'Airoli', 'Vashi', 'Powai', 'Kurla']
# Added more categories
CATEGORIES = ['Plumber', 'Electrician', 'AC Repair', 'Tiffin Service', 'Home Nursing', 'Carpenter', 'Painters', 'Pest Control', 'Movers & Packers']
NAMES = {
    'Plumber': ['Raju Pipes', 'LeakFix Pro', 'Ganesh Plumbing', 'City Plumbers', 'A1 Water Works', 'Thane Taps'],
    'Electrician': ['Current Shock', 'LightHouse', 'PowerFix', 'Circuit Breakers', 'Voltage Kings', 'Bright Sparks'],
    'AC Repair': ['Cool Breeze', 'Frostbite AC', 'Chillex Services', 'Snowfall Repair', 'Air Master', 'Zero Degree'],
    'Tiffin Service': ['Annapurna Dabba', 'Maa ki Rasoi', 'SpiceBox', 'Dadar Delights', 'Healthy Tiffins', 'Yummy Box'],
    'Home Nursing': ['Care+ Nurses', 'Seva Home Care', 'ElderHelp', 'LifeLine Nursing', 'Angel Care', 'Happy Seniors'],
    'Carpenter': ['WoodWorks', 'Furniture Fix', 'Hammer & Nail', 'Teak Masters', 'Modern Carpentry', 'Woody'],
    'Painters': ['Color Home', 'Asian Paints Pro', 'Wall Masters', 'Dream Walls', 'Rainbow Painters', 'Shine On'],
    'Pest Control': ['Bug Busters', 'NoRoach', 'Termite Terminators', 'CleanHome', 'PestFree', 'SafeSpray'],
    'Movers & Packers': ['Shift Easy', 'Safe Move', 'Speedy Packers', 'Mumbai Movers', 'Box It Up', 'Relocate Now']
}

def generate_mock_data():
    """Generates 100+ fake service providers"""
    data = []
    service_id = 1
    for cat in CATEGORIES:
        # Increased to 15 per category
        for _ in range(15):
            name_base = random.choice(NAMES[cat])
            location = random.choice(LOCATIONS)
            data.append({
                "id": service_id,
                "name": f"{name_base} {location}",
                "category": cat,
                "location": location,
                "rating": round(3.5 + random.random() * 1.5, 1),
                "reviews": random.randint(10, 500),
                "price": random.randint(200, 700),
                "isVerified": random.choice([True, False]),
                "isBusy": random.random() > 0.85, # 15% chance of being busy
                "lat": 19.0 + (random.random() * 0.25),
                "lng": 72.8 + (random.random() * 0.25),
                "image": f"https://api.dicebear.com/7.x/avataaars/svg?seed={name_base}{service_id}",
                "badges": ["Fast Response", "Masked"] if random.random() > 0.5 else [],
                # Added Phone and Experience
                "phone": f"+91 {random.randint(7000000000, 9999999999)}",
                "experience": f"{random.randint(2, 20)} Years"
            })
            service_id += 1
    return data

all_services = generate_mock_data()

# --- ROUTES ---

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/services')
def get_services():
    return jsonify(all_services)

@app.route('/api/diagnose', methods=['POST'])
def ai_diagnose():
    # Simulation
    return jsonify({
        "issue": "Worn Washer / Pipe Joint",
        "confidence": "94%",
        "part_cost": "₹40 - ₹80",
        "labor_cost": "₹250 - ₹350",
        "total_estimate": "₹350 - ₹450"
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)