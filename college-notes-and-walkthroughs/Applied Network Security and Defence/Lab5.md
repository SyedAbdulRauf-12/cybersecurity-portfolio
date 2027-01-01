# Implementing Basic Network Access Control using pfSense

This is a lab activity that we will be doing with our existing setup. As you remember we have setup our Kali, Fedora
and Metasploitable VMs on our hypervisor Virtual Box.  
<br>
Before continuing with our lab activity, let us understand,

## 5.1. What is Network Access Control (NAC)?
Network Access Control is a security mechanism that controls which devices and users can access an internal network i.e.
an organizations network. It is like the guard at the front gate of an organization that checks and monitors who is going to enter, 
where they can go and how much of an authorization they have.  
If the device or user pass the initial checks, they are granted access to the internal network i.e. the organizations network.

## 5.2. Why NAC?
The company wants to ensure that:
- Only authorized employees can access the internal network.
- Guest users can access the internet but not internal servers.
- Unknown devices are blocked.
- Infected or non-compliant devices are restricted.

NAC helps enforce these requirements. Without the NAC enforcing the requirements or rules:
- Anyone can connect to an open port and gain access.
- Employees may connect their personal laptops.
- Unauthorized devices will be able to access sensitive information or internal resources.
- Infected devices may spread their malware to other devices.
- Guest devices could access confidential accounts or information.

## 5.3. The 5 components of NAC architecture
1. Endpoint / Supplicant is the device that is asking for access e.g. laptop, printer, phone etc.
2. Network access Device or Authenticator is the physical or virtual gatekeeper enforcing the decision e.g. managed switch, firewall etc.
3. Authentication Server checks credentials against a directory like Active Directory e.g. RADIUS, FreeRADIUS
4. NAC policy server evaluates the rules and decides what level of access to grant e.g. Corpo vs guest VLAN vs IoT VLAN
5. Remediation network is an Isolated waiting room where non compliant or outdated devices can download patches or updates before being let into the main network.

## 5.4. AAA Framework
- Authentication: Who are you? Prove the identity via username, password, MFA
- Authorization: What can you do? Decides what resources you are allowed to access once verified. e.g. guests get only internet, printers get only print server.
- Accounting: What did you do? Logging the login/logout times, username, IP's and success/failure events for audit and incident investigations.

## 5.5. IEEE 802.1XX, EAP & RADIUS
- The IEEE 802.1X is a standard the locks down a switch port or Wi-Fi connection until authentication finishes.
 
Supplicant -> Authenticator -> Authentication Server

(Device) -> (Switch/AP) -> (RADIUS)

- EAP or Extensible Auth Protocol is the messaginng framework that carries the credentials between Supplicant and Authenticator. Common types include  
EAP-TLS(Secure digital certs), PEAP (Protected tunnels), EAP-TTLS (secure tunnel for auth).
- RADIUS is the protocol that lets the switch ask the server "should I let this device in?", The serveer replies in one of 3 responses:
    1. Access-Accept: Authentication has passed, grants access
    2. Access-Reject: Authentication has failed, Connection denied
    3. Access-Challenge: More info is needed, MFAF

## 5.6. Lab


