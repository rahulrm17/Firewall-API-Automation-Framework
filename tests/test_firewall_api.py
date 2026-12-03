import pytest
from logger_config import logger
import time
import json

@pytest.mark.parametrize(
    "interface_name, expected_status",
    [
        ("ethernet1/1", "up"),
        ("ethernet1/2", "down")
    ]
)
@pytest.mark.interface
def test_individual_interface_status(api_request, interface_name, expected_status):

    response = api_request.get(
        "/api/firewall/PA-VM-001/interfaces"
    )

    assert response.status == 200

    data = response.json()

    interface_found = False

    for interface in data:

        if interface["name"] == interface_name:

            assert interface["status"] == expected_status

            interface_found = True

    assert interface_found == True

@pytest.mark.authentication
def test_firewall_authentication(api_request):

    response = api_request.get(
        "/api/firewall/PA-VM-001"
    )

    assert response.status == 200

    logger.info("API authentication successful")

@pytest.mark.firewall
def test_firewall_information(api_request):

    response = api_request.get(
        "/api/firewall/PA-VM-001"
    )

    assert response.status == 200

    data = response.json()

    assert data["device_id"] == "PA-VM-001"
    assert data["hostname"] == "PA-VM-Testbed"
    assert data["model"] == "PA-VM"
    assert data["panos_version"] == "11.1.10"
    assert data["status"] == "Running"

    logger.info("Firewall information validation successful")

@pytest.mark.firewall
def test_invalid_device(api_request):

    response = api_request.get(
        "/api/firewall/PA-VM-999"
    )

    assert response.status == 404

    data = response.json()

    assert data["error"] == "Device not found"

    logger.info("Invalid device validation successful")


def test_interface_status(api_request):

    response = api_request.get(
        "/api/firewall/PA-VM-001/interfaces"
    )

    assert response.status == 200

    data = response.json()

    assert len(data) == 2

    assert data[0]["name"] == "ethernet1/1"
    assert data[0]["status"] == "up"

    assert data[1]["name"] == "ethernet1/2"
    assert data[1]["status"] == "down"

    logger.info("Interface validation successful")

@pytest.mark.ha
def test_ha_status(api_request):

    response = api_request.get(
        "/api/firewall/PA-VM-001/ha"
    )

    assert response.status == 200

    data = response.json()

    assert data["enabled"] == True

    assert data["local_state"] == "active"

    assert data["peer_state"] == "passive"

    logger.info("HA status validation successful")

@pytest.mark.authentication
def test_invalid_authentication(api_request):

    response = api_request.get(
        "/api/firewall/PA-VM-001",
        headers={
            "X-PAN-KEY": "wrong_key"
        }
    )

    assert response.status == 401

    data = response.json()

    assert data["error"] == "Unauthorized"

    logger.info("Invalid authentication validation successful")

@pytest.mark.firewall
def test_firewall_status_failure(api_request):

    response = api_request.get(
        "/api/firewall/PA-VM-001"
    )

    assert response.status == 200

    data = response.json()

    # Deliberately incorrect expected value
    assert data["status"] == "Stopped"

def test_firewall_api_response_time(api_request):

    start_time = time.time()

    response = api_request.get(
        "/api/firewall/PA-VM-001"
    )

    end_time = time.time()

    response_time = (end_time - start_time) * 1000

    assert response.status == 200

    logger.info(f"API Response Time: {response_time:.2f} ms")

    assert response_time < 2000



#post validation
def test_create_firewall_rule(api_request):

    rule_data = {
        "name": "Allow-Web-Traffic",
        "source": "192.168.1.10",
        "destination": "10.0.0.10",
        "application": "web-browsing",
        "action": "allow"
    }

    response = api_request.post(
        "/api/firewall/rules",
        data=rule_data
    )

    assert response.status == 201

    data = response.json()

    assert data["message"] == "Firewall rule created successfully"

    assert data["rule"]["name"] == "Allow-Web-Traffic"

    logger.info("Firewall rule creation validation successful")

def test_create_firewall_rule_without_name(api_request):

    rule_data = {
        "source": "192.168.1.10",
        "destination": "10.0.0.10",
        "action": "allow"
    }

    response = api_request.post(
        "/api/firewall/rules",
        data=json.dumps(rule_data),
        headers={"Content-Type": "application/json"}
    )

    assert response.status == 400

    data = response.json()

    assert data["error"] == "Rule name is required"

    logger.info("Invalid firewall rule validation successful")


#PUT
def test_update_firewall_rule(api_request):

    rule_data = {
        "action": "deny"
    }

    response = api_request.put(
        "/api/firewall/rules/Allow-Web-Traffic",
        data=json.dumps(rule_data),
        headers={"Content-Type": "application/json"}
    )

    assert response.status == 200

    data = response.json()

    assert data["message"] == "Firewall rule updated successfully"

    assert data["rule_name"] == "Allow-Web-Traffic"

    assert data["updated_action"] == "deny"

    logger.info("Firewall rule update validation successful")

#DELETE
def test_delete_firewall_rule(api_request):

    response = api_request.delete(
        "/api/firewall/rules/Allow-Web-Traffic"
    )

    assert response.status == 200

    data = response.json()

    assert data["message"] == "Firewall rule deleted successfully"

    assert data["deleted_rule"] == "Allow-Web-Traffic"

    logger.info("Firewall rule deletion validation successful")

