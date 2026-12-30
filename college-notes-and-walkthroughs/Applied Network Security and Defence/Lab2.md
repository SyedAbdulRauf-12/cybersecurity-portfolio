# Lab 2: Network Segmentation and DMZ architecture
- We will learn about Network Segmentation and the Demilitarized zone in this lab.
- We will perform this lab using CISCO Packet Tracer.

## 2.1 Network Segmentation 
- A **Flat Network** has no barriers inside, once an attacker breaches the perimeter, they have unrestricted lateral movement across all the devices that are connected to that network.
- **Network segmentation** is dividing a computer network into smaller subnetworks or zones to improve security and performance.
- Some benefits of network segmentation are:
    - Containment of breaches
    - Reduces the attack surface
    - Improves compliance to security standards
- Zones are typically categorized according to trust levels i.e. Internal/LAN, DMZ, External/WAN

## 2.2 Demilitarized Zone Architecture
- It is a physical or logical subnetwork that exposes an organizations public facing services to the untrusted Internet.
- The main purpose is to shield the internal corporate network from direct attack by public facing servers.
- There are mainly 2 designs:
    - Single Firewall with 3 interfaces i.e. WAN, LAN and DMZ
    - Dual Firewall, External Firewall which separates WAN from DMZ, Internal Firewall which separates DMZ from LAN.

## 2.3 Lab
