from flask import Flask, jsonify, request
from network_api import get_all_devices, get_device_by_id, get_active_devices, update_device_status, generate_device_report

app = Flask(__name__)

@app.route('/devices', methods=['GET'])
def list_devices():
    """Get all network devices"""
    devices = get_all_devices()
    return jsonify(devices), 200

@app.route('/devices/<int:device_id>', methods=['GET'])
def get_device(device_id):
    """Get a specific device"""
    device = get_device_by_id(device_id)
    if device:
        return jsonify(device), 200
    return jsonify({"error": "Device not found"}), 404

@app.route('/devices/active', methods=['GET'])
def active_devices():
    """Get only active devices"""
    devices = get_active_devices()
    return jsonify(devices), 200

@app.route('/devices/<int:device_id>/status', methods=['PUT'])
def update_status(device_id):
    """Update device status"""
    data = request.get_json()
    device = update_device_status(device_id, data["status"])
    if device:
        return jsonify(device), 200
    return jsonify({"error": "Device not found"}), 404

@app.route('/report', methods=['GET'])
def network_report():
    """Get full network report"""
    report = generate_device_report()
    return jsonify(report), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)