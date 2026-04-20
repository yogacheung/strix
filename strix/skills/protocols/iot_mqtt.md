---
name: iot_mqtt
description: Advanced techniques for testing and exploiting MQTT protocols in IoT environments.
---

# 🛰️ IoT MQTT Security Testing

## 🎯 Overview

MQTT (Message Queuing Telemetry Transport) is the standard messaging protocol for IoT. Due to its lightweight nature, security is often overlooked, leading to significant vulnerabilities like anonymous access, data leakage, and unauthorized device control.

---

## 🛠️ Advanced Techniques

### 1. Anonymous Access & Weak Auth
Many MQTT brokers are deployed with default configurations allowing anonymous connections or using common weak credentials.

**Testing Steps:**
- Attempt connection without credentials:
  ```bash
  mosquitto_sub -h <target_ip> -p 1883 -t "#" -v
  ```
- Brute-force common credentials (e.g., `admin:admin`, `root:root`).

### 2. Topic Wildcard Subscription
Using the `#` wildcard allows an attacker to subscribe to all topics on the broker, potentially capturing sensitive telemetry and control messages.

**Testing Steps:**
- Subscribe to the root wildcard:
  ```bash
  mosquitto_sub -h <target_ip> -t "#" -v
  ```
- Look for sensitive data:
  - `/devices/+/status` (Device state)
  - `/users/+/location` (GPS data)
  - `/config/secrets` (API keys/credentials)

### 3. Command Injection & Control
If the broker allows publishing to control topics, an attacker can send unauthorized commands to IoT devices.

**Testing Steps:**
- Identify control topics: e.g., `/home/living_room/light/set`.
- Attempt to toggle device state:
  ```bash
  mosquitto_pub -h <target_ip> -t "/home/living_room/light/set" -m '{"state": "ON"}'
  ```
- Look for firmware update topics: `/firmware/update/url`.

### 4. Retained Message Triage
Retained messages are stored by the broker and sent to any new subscriber. They often contain historical configuration or the last known state of a device.

**Testing Steps:**
- Check for retained messages on sensitive topics.
- Analyze retained payloads for hardcoded tokens or internal IP addresses.

---

## 🧪 Validation & PoC

### Confirming Broker Misconfiguration
- **Vulnerability**: Anonymous Access Allowed.
- **PoC**: Successful connection and message reception from `#` topic without providing a username or password.

### Confirming Unauthorized Control
- **Vulnerability**: Lack of Authorization on Control Topics.
- **PoC**: Observing a change in device status (telemetry) after publishing a command to a `/set` or `/cmd` topic.

---

## ⚠️ Safety & Exclusions
- **Connection Flooding**: Avoid high-frequency connections that may trigger DoS on low-power IoT gateways.
- **System-Wide Commands**: Be cautious when publishing to wildcards or broadcast topics (e.g., `cmnd/tasmotas/POWER`).
