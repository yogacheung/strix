---
name: iot_coap_matter
description: Security auditing techniques for CoAP/DTLS, Matter, Thread, and BLE GATT IoT protocols.
---

# CoAP, Matter/Thread & BLE GATT Security Auditing

## Overview

Modern constrained IoT deployments rely on CoAP over UDP (ports 5683/5684), Matter over Thread/Wi-Fi, and Bluetooth Low Energy (BLE GATT) for commissioning and telemetry. Auditing these protocols prevents unauthorized device pairing, amplification abuse, and credential disclosure.

## MITRE ATT&CK for ICS / IoT Mapping
- **T0830**: Adversary-in-the-Middle (insecure BLE Just Works pairing or plaintext CoAP)
- **T0848**: Rogue Master (unauthorized Matter/Thread commissioner)
- **T0859**: Valid Accounts / Hardcoded Commissioning Keys

## Defensive Audit Checklist
1. **CoAP over DTLS**: Verify port 5683 (plaintext CoAP) is disabled on untrusted networks and DTLS 1.2/1.3 (port 5684) with PSK or RPK/X.509 is enforced.
2. **Resource Discovery Hardening**: Restrict `/.well-known/core` responses to authenticated peers to prevent UDP amplification.
3. **BLE Secure Connections**: Audit GAP pairing flags to ensure `LESC` + MITM protection (Numeric Comparison or Passkey) rather than `Just Works`.
4. **Matter Commissioning**: Verify unique per-device setup passcodes, Device Attestation Certificates (DAC), and short commissioning windows.
5. **OTA Integrity**: Require signed firmware images (ECDSA/Ed25519) with anti-rollback counters.
