# Lab 1.0: Setting up a firewall between two devices

- In this lab we are going to set up a free and open source firewall in between two devices.
- Here the two devices refer to two Virtual Machines (Kali and Fedora). Please read how to set them up in the respective notes.
- I will show the activity between the two devices before and after placing a firewall in between them and how their communications are affected.

## 1.1. Before the placing of the great firewall: pfSense
The first step will be to find out the ip addresses of both machines for them to connect without any firewall in between.  
Kali will be mimicking an attacker device while Fedora is the victim. We keep both machines on the same network without any restrictions, such a network is called a **"Flat Network"**.
Before we start up the VMs, we change their network adapters to point to the same internal network, for e.g. **"LAN_NET"**.
1. We run the following commands to check the machines ip addresses. 
    - `ip a` : displays the available interfaces.
    - `sudo ip addr add <ip-address> dev <iface-name>` : allows us to assign a temporary ip address for this lab.
    - `sudo nmcli set dev <iface-name> managed no` : sometimes the Network manager will interfere with its DHCP settings, we will disable it for now using this command.  
    Run the above command again and check with the first command, if the ip address has been assigned.
- Fedora :
<img width="477" height="311" alt="image" src="https://github.com/user-attachments/assets/c8b573f9-dee6-4cff-bc52-608b0af617f8" />

- Kali :
<img width="400" height="350" alt="image" src="https://github.com/user-attachments/assets/799316b9-df98-4ad2-88c1-097bc19a87bc" />

2. After the ip addresses have been assigned and verified. We start a NetCat listener on Fedora and Kali connects to it without any problem.  
    - `nc -lvnp 4444` : On fedora, it starts a netcat listener on port 4444
    - `nc -vn <ip-address> 4444` : On kali, it connects to the listening port of Fedora and we can send messages through.
    
<img width="347" height="95" alt="image" src="https://github.com/user-attachments/assets/cfdc1c4a-c00d-466a-adcb-83dba5d17ab3" /> <img width="442" height="136" alt="image" src="https://github.com/user-attachments/assets/7445302b-6631-4605-ac35-d20698544d3b" />

## 1.2. Placing the great firewall: pfSense
We saw that in a flat network, the attacker can easily connect to any device that is on the same network. Now lets place the firewall in between the two devices.
1. Change Fedora network adapter to Internal Network - 'LAN-NET' (Protected side)
<img width="292" height="39" alt="image" src="https://github.com/user-attachments/assets/5dbae601-13ad-482b-8ee8-f4e8e4d5da65" />

2. Change Kali network adapter to Internal Network - 'WAN-NET' (Open side)
<img width="303" height="42" alt="image" src="https://github.com/user-attachments/assets/731fcf3e-9859-444c-9719-5584d50b55bf" />

3. Add two network adapters to pfSense - 'WAN-NET' and 'LAN-NET'
<img width="295" height="53" alt="image" src="https://github.com/user-attachments/assets/6ae1446a-b1ba-447d-8805-47eb0e0c3956" />

Now the traffic between these two devices is being "Routed" by the pfSense firewall. But it still doesnt stop any attacker because its still only working as a router. 
To set up the pfSense firewall, check the related file on 'pfSense setup'. 
    - `sudo ip route add default via <ip-address-gateway>` : Sometimes Kali or Fedora Network manager interferes and changes the ip's or wont assign a proper gateway, to avoid that, we assign proper gateway.

1. Open the web GUI of pfSense on Fedora. Head to Interfaces -> WAN -> Uncheck block private ip addresses -> Save
<img width="367" height="180" alt="image" src="https://github.com/user-attachments/assets/36442a4a-21dd-412a-b811-7f140cd8774a" />

2. LAN already has a default all allow rule, We shall head over to Firewalls -> Rules -> WAN -> Create rule for Allow all
Action - Pass | Protocol: Any | Source: Any | Destination: Any

3. Open Kali. Start a netcat listener on Fedora and observe that Kali still connects even after pfSense is placed in between.
<img width="346" height="112" alt="image" src="https://github.com/user-attachments/assets/1233d6b1-c462-4bb3-a3ac-45e17ade031d" /> <img width="419" height="182" alt="image" src="https://github.com/user-attachments/assets/123394ae-317c-43ed-b551-3b1cd8e883e4" />


## 1.3. Adding rules to the great firewall: pfSense
Without any rules, pfSense allows all traffic through it. We must add rules that can stop such malicious traffic.
1. Firewall -> Rules -> 

<img width="364" height="229" alt="image" src="https://github.com/user-attachments/assets/3f01e5f0-83f3-474f-b548-63d7325c242b" /> <img width="364" height="229" alt="image" src="https://github.com/user-attachments/assets/56d7eec8-03ff-493b-a8ea-ddb1d1ee87ba" />

2. After creating the rules, we try once again to listen on Fedora and connect with Kali, but we are hit with a 'Connection Timed out' prompt. This means our newly created rule is working perfectly.
<img width="481" height="76" alt="image" src="https://github.com/user-attachments/assets/73531ec7-48f2-4fd0-89a4-c99b896df3f8" /> <img width="452" height="470" alt="image" src="https://github.com/user-attachments/assets/f1ab7a95-fa07-4223-9226-51e6a66319ab" />

This concludes our Lab 1. We can see the results of our rules blocking the connection from Kali. The best practice for firewalls is to default deny all connections and only allow trusted connections after verification.






