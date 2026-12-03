firewall = {
    "device_id": "PA-VM-001",
    "hostname": "PA-VM-Testbed",
    "model": "PA-VM",
    "panos_version": "11.1.10",
    "serial_number": "SIMULATED-12345",
    "status": "Running",

    "interfaces": [
        {
            "name": "ethernet1/1",
            "ip_address": "192.168.1.1",
            "status": "up"
        },
        {
            "name": "ethernet1/2",
            "ip_address": "192.168.2.1",
            "status": "down"
        }
    ],

    "ha_status": {
        "enabled": True,
        "local_state": "active",
        "peer_state": "passive"
    }
}