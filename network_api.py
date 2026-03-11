import requests
import json

# Simulated network devices (in real world these would be actual routers/switches)
DEVICES = [
    {"id": 1, "name": "Router-1", "ip": "192.168.1.1", "type": "router", "status": "active"},
    {"id": 2, "name": "Switch-1", "ip": "192.168.1.2", "type": "switch", "status": "active"},
    {"id": 3, "name": "Router-2", "ip": "192.168.1.3", "type": "router", "status": "inactive"},
]

def get_all_devices():
    """Get all network devices"""
    return DEVICES

def get_device_by_id(device_id):
    """Get a specific device by ID"""
    for device in DEVICES:
        if device["id"] == device_id:
            return device
    return None

def get_active_devices():
    """Get only active devices"""
    return [d for d in DEVICES if d["status"] == "active"]

def update_device_status(device_id, status):
    """Update status of a device"""
    for device in DEVICES:
        if device["id"] == device_id:
            device["status"] = status
            return device
    return None

def generate_device_report():
    """Generate a network report"""
    total = len(DEVICES)
    active = len(get_active_devices())
    inactive = total - active
    
    report = {
        "total_devices": total,
        "active_devices": active,
        "inactive_devices": inactive,
        "devices": DEVICES
    }
    return report

if __name__ == "__main__":
    print("=== Network Device Report ===")
    report = generate_device_report()
    print(json.dumps(report, indent=2))