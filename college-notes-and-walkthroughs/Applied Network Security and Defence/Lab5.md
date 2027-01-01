# Lab 5: Implementing Basic Network Access Control using pfSense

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

## 5.6. Lab Activity
1. Lets verify the Network Adapters on our VBox,  
- pfSense -> Adapter 1: WAN_NET, Adapter 2: LAN_NET
- Kali Linux -> Internal Network -> WAN_NET
- Mint Linux -> Internal Network -> LAN_NET
- Check the screen on pfSense for verification of adapters and IP's.  
  <img width="326" height="153" alt="image" src="https://github.com/user-attachments/assets/2ca9cfb5-cd1c-4513-acfb-e01ef8a04fcc" />


2. Now we will disable Private network block on pfsense WAN
  - open the pfSense web gui on Mint - //192.168.20.1
  - Interfaces -> WAN -> Scroll down to **Reserved Networks** -> Uncheck Block private networks and loopback addresses -> Click save and apply.
<img width="971" height="431" alt="image" src="https://github.com/user-attachments/assets/16365827-cf96-4de0-9e39-10580d14fdee" />
<img width="487" height="161" alt="image" src="https://github.com/user-attachments/assets/a9557be4-b7a4-4b21-91a8-0789050c7452" />

3. Now we check Employee Rules on LAN
- Firewall -> Rules -> LAN -> "Default allow LAN to any rule" has to be present
<img width="985" height="266" alt="image" src="https://github.com/user-attachments/assets/41d4b0ab-097a-47f8-8388-a457a6b02de2" />
<img width="480" height="169" alt="image" src="https://github.com/user-attachments/assets/b7d080db-ab2b-4617-b6c2-ce85ff02fc72" />

- Let's verify by connecting to Kali from Mint.
<img width="465" height="339" alt="image" src="https://github.com/user-attachments/assets/293ce1d0-4446-4952-8bd7-6ff8c7085ecc" />

4. Let us now enforce Guest/untrusted restriction on WAN
- Firewall -> Rules -> WAN -> Add Block rule to keep Kali from Reaching Mint and rest of LAN network
<img width="495" height="98" alt="image" src="https://github.com/user-attachments/assets/ee17c31a-27fd-481d-b6aa-8b46d4165fb1" />

5. Let us test both directions and capture proof.
- From Mint Linux: Traffic should flow out side

  <img width="345" height="129" alt="image" src="https://github.com/user-attachments/assets/95ed7075-27b4-4425-9cd8-e63a1e3ab001" />
- From Kali Linux: Traffic should fail.

  <img width="357" height="119" alt="image" src="https://github.com/user-attachments/assets/58fa49a7-dd32-4ce1-986b-6910fdd182cf" />
- Verify logs on pfSense: See the fresh entries of the ICMP protocol
<img width="602" height="144" alt="image" src="https://github.com/user-attachments/assets/121e220c-10ff-4c39-a9d3-858d6b45b201" />

Now that the WAN and LAN boundaries are defined, We have to give both Kali and Mint internet access. 
-	Shutdown pfSense completely and add a 3rd adapter to pfSense and attach it to NAT. Verify it is successful by seeing the 3rd adapter appear on the pfsense screen as em2 or check it via web gui.
-	Interfaces -> Assignments -> add. It will appear as OPT1  
<img width="331" height="141" alt="image" src="https://github.com/user-attachments/assets/309137e2-cd36-4dab-a244-25b099e81bcb" />  
<br>
<img width="483" height="132" alt="image" src="https://github.com/user-attachments/assets/e1e66f5b-d8df-4d95-a7fb-4a5764edb395" />  

- Go to Interfaces again and click on OPT1
- Enable Interface and set ipv4 config type to DHCP.
<img width="433" height="137" alt="image" src="https://github.com/user-attachments/assets/2db41b55-6dbd-4836-a634-4ec2cf3c825c" />  

- Status -> Interfaces -> Scroll down to OPT1 Interface and check the IPv4 address. If DHCP shows down, click on the red button.
  <img width="601" height="205" alt="image" src="https://github.com/user-attachments/assets/9f658ded-8df1-41ea-b1f0-91b216341375" />
  
6. We will now set the default gateway so that the traffic can be routed to the Internet.
- Go to System -> Routing -> Gateways
- Check if OPT1_DHCP is present.
<img width="941" height="431" alt="image" src="https://github.com/user-attachments/assets/2a68407d-fdb7-4749-b692-37de2ce89a63" />

-	Select it as your Default gateway for IPv4. 
<img width="786" height="370" alt="image" src="https://github.com/user-attachments/assets/d088be87-4ed1-487b-aa70-c3a10c2102f8" />  

-	Now go to Diagnostics -> Ping. Enter hostname as 8.8.8.8 and ping it. 
<img width="711" height="427" alt="image" src="https://github.com/user-attachments/assets/36d91572-d292-498a-b32a-2a8459369b03" />  

-	You should get a response and 0% packet lost. 
<img width="527" height="252" alt="image" src="https://github.com/user-attachments/assets/310af98c-0cfd-4b04-a683-ee5e6a638711" />

7. We will add outbound NAT for the subnets.
- Go to Firewall -> NAT -> Outbound -> Change the mode to Hybrid Outbound NAT rule generation.
<img width="820" height="355" alt="image" src="https://github.com/user-attachments/assets/83cdb710-ecf2-4691-819e-b513e09a4e07" />

- In the mappings section, add two mappings with source WAN subnet, LAN subnet and NAT address OPT1 Address. Now save and apply the changes.
<img width="941" height="186" alt="image" src="https://github.com/user-attachments/assets/2eb26a75-84fd-4087-a505-d6c71196ce62" />


- Go to Firewall -> Rules -> WAN and add a new rule with source WAN subnets that allows Kali to pass traffic to the Internet.
<img width="941" height="283" alt="image" src="https://github.com/user-attachments/assets/15ded18c-e81d-48d9-b3d5-d5e0a585909d" />



8. Now let us test the new adapter. Now we should be able to be connect to the internet from both devices but Kali shouldn’t be able to connect to the Internal Mint device. 
- We ping 8.8.8.8 to test internet connection and then Kali to check the connections. Both are going through with 0% packet loss.
<img width="542" height="364" alt="image" src="https://github.com/user-attachments/assets/ff36f689-0e6b-4931-82db-6ed849ce01a9" />

-	From Kali, we still cant connect to Mint but we are able to ping the Google server.
<img width="583" height="339" alt="image" src="https://github.com/user-attachments/assets/4cdebbbc-0c0b-47af-8b7f-d54e4083140e" />  


This marks the end of the lab. We configured network addresses of two VMs via pfSense Web GUI.   

One VM is the GUEST and the other is an EMPLOYEE. Both machines can access the internet, but GUEST can’t connect to the EMPLOYEE device, but EMPLOYEE can access GUEST and Internet. This is how we have enforced NAC.  

-Syed Abdul Rauf, 2026








