from flask import Flask, jsonify, request
from firewall_data import firewall


app = Flask(__name__)
# Authentication function
def check_auth():

    api_key = request.headers.get("X-PAN-KEY")

    if api_key != "dummy123":
        return False

    return True


# Get firewall information
@app.route("/api/firewall/<device_id>", methods=["GET"])
def get_firewall(device_id):

    if not check_auth():
        return jsonify({"error": "Unauthorized"}), 401

    if device_id != firewall["device_id"]:
        return jsonify({"error": "Device not found"}), 404

    return jsonify(firewall), 200


# Get interface information
@app.route("/api/firewall/<device_id>/interfaces", methods=["GET"])
def get_interfaces(device_id):

    if not check_auth():
        return jsonify({"error": "Unauthorized"}), 401

    if device_id != firewall["device_id"]:
        return jsonify({"error": "Device not found"}), 404

    return jsonify(firewall["interfaces"]), 200


# Get HA information
@app.route("/api/firewall/<device_id>/ha", methods=["GET"])
def get_ha_status(device_id):

    if not check_auth():
        return jsonify({"error": "Unauthorized"}), 401

    if device_id != firewall["device_id"]:
        return jsonify({"error": "Device not found"}), 404

    return jsonify(firewall["ha_status"]), 200

#POST
@app.route("/api/firewall/rules", methods=["POST"])
def create_firewall_rule():

    if not check_auth():
        return jsonify({"error": "Unauthorized"}), 401

    rule_data = request.get_json()

    if not rule_data or "name" not in rule_data:
        return jsonify({"error": "Rule name is required"}), 400

    return jsonify({
        "message": "Firewall rule created successfully",
        "rule": rule_data
    }), 201

@app.route("/api/firewall/rules/<rule_name>", methods=["PUT"])
def update_firewall_rule(rule_name):

    if not check_auth():
        return jsonify({"error": "Unauthorized"}), 401

    rule_data = request.get_json()

    if not rule_data or "action" not in rule_data:
        return jsonify({"error": "Action is required"}), 400

    return jsonify({
        "message": "Firewall rule updated successfully",
        "rule_name": rule_name,
        "updated_action": rule_data["action"]
    }), 200

@app.route("/api/firewall/rules/<rule_name>", methods=["DELETE"])
def delete_firewall_rule(rule_name):

    if not check_auth():
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify({
        "message": "Firewall rule deleted successfully",
        "deleted_rule": rule_name
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)