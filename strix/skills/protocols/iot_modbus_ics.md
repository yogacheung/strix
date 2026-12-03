---
name: iot_modbus_ics
description: Defensive security auditing and resilience testing for Modbus TCP/RTU and industrial PLC gateways.
---

# Industrial Modbus TCP/RTU Security Auditing

## Overview

Modbus TCP (port 502) and Modbus RTU are widely deployed in industrial control systems (ICS/SCADA) for PLC and sensor telemetry. Legacy deployments lack built-in authentication and encryption, making strict network segmentation, allowlisting, and function-code auditing essential.

## MITRE ATT&CK for ICS Mapping
- **T0855**: Unauthorized Command Message (e.g., unauthorized FC05 Write Single Coil, FC06 Write Single Register, FC15/FC16 Multiple Writes)
- **T0836**: Modify Parameter (altering safety thresholds or actuator setpoints)
- **T0869**: Standard Application Layer Protocol

## Defensive Audit Checklist
1. **Network Segmentation**: Verify TCP/502 is reachable only from authorized HMI/SCADA subnets (Purdue Model Level 1–2 isolation).
2. **Function-Code Allowlisting**: Enforce deep-packet inspection (DPI) blocking write function codes (`FC05`, `FC06`, `FC15`, `FC16`) from read-only monitoring hosts.
3. **Modbus/TCP Security (TLS)**: Migrate critical links to Modbus/TCP Security over port 802 with mutual X.509 authentication.
4. **Safety Interlock Separation**: Ensure Safety Instrumented Systems (SIS) are air-gapped from routine Modbus polling networks.
5. **Anomaly Monitoring**: Alert on unexpected Unit ID sweeps, broadcast writes (Unit ID 0), or out-of-range register writes.
