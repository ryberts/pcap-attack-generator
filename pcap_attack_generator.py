# pcap_attack_generator_fixed.py
from scapy.all import *
import random
import time
import os
from datetime import datetime

def print_banner():
    """Display awesome banner"""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║           PCAP ATTACK SIMULATION TEST GENERATOR              ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def print_menu():
    """Display attack selection menu"""
    print("\n" + "="*60)
    print("🛡️ SELECT ATTACK TYPE TO GENERATE")
    print("="*60)
    print("1. 🎯 Port Scanning (T1046)")
    print("2. 💾 Data Exfiltration (T1041)") 
    print("3. 🌐 DNS Tunneling (T1071.004)")
    print("4. 🚨 Suspicious Ports (T1571)")
    print("5. 🔄 Lateral Movement (T1021)")
    print("6. 🎪 Comprehensive Attack (All Types)")
    print("7. 📊 Normal Traffic Only (Baseline)")
    print("8. 🔧 Custom Configuration")
    print("0. ❌ Exit")
    print("="*60)

def ensure_pcap_extension(filename):
    """Ensure filename ends with .pcap"""
    if not filename.endswith('.pcap'):
        filename += '.pcap'
    return filename

def generate_random_ip(base_network):
    """Generate random IP within network"""
    return f"{base_network}{random.randint(1, 254)}"

def generate_random_port():
    """Generate random source port"""
    return random.randint(1024, 65535)

def generate_random_data():
    """Generate random data payload for exfiltration"""
    data_types = [
        "CONFIDENTIAL", "SECRET", "CLASSIFIED", "PROPRIETARY", 
        "SENSITIVE", "RESTRICTED", "INTERNAL", "PRIVATE"
    ]
    file_types = [
        "DOCUMENT", "DATABASE", "BACKUP", "CONFIG", "LOGS", 
        "CREDENTIALS", "KEYS", "CERTIFICATES"
    ]
    
    return f"{random.choice(data_types)}_{random.choice(file_types)}_{random.randint(1000,9999)}_" + "X" * random.randint(200, 800)

def generate_random_domain():
    """Generate random malicious domain"""
    domains = [
        "malicious-c2.com", "suspicious-update.net", "data-exfil.org",
        "command-control.xyz", "stealth-tunnel.io", "covert-channel.biz"
    ]
    return random.choice(domains)

def generate_random_encoded_payload():
    """Generate random base64-like encoded payload"""
    prefixes = [
        "d2luZG93c191cGRhdGVf", "c2VjcmV0X2tleV8", "Y29uZmlnX2RhdGFf",
        "dXNlcl9wcm9maWxlXw", "c3lzdGVtX2luZm9f", "bmV0d29ya19tYXBf",
        "cGFzc3dvcmRzX2RiXw", "ZW1haWxfZGF0YV8w", "ZmlsZXNfYXJjaGl2ZQ"
    ]
    return random.choice(prefixes) + f"{random.randint(1000, 9999)}"

def generate_port_scanning(filename=None):
    """Generate port scanning attack PCAP - RANDOMIZED"""
    if not filename:
        filename = f"port_scanning_{datetime.now().strftime('%H%M%S')}.pcap"
    else:
        filename = ensure_pcap_extension(filename)
    
    print("🔍 Generating Port Scanning attack...")
    packets = []
    
    # RANDOM: Different attacker IP each time
    attacker_ip = f"10.1.{random.randint(1, 254)}.{random.randint(1, 254)}"
    target_ip = f"192.168.{random.randint(1, 5)}.{random.randint(100, 250)}"
    
    # RANDOM: Different port range each time
    start_port = random.choice([20, 80, 135, 443, 1000])
    end_port = start_port + random.randint(200, 500)
    ports_to_scan = list(range(start_port, end_port, random.randint(3, 10)))
    
    print(f"   Scanning {len(ports_to_scan)} ports from {attacker_ip} to {target_ip}")
    print(f"   Port range: {start_port}-{end_port}")
    
    for i, port in enumerate(ports_to_scan):
        # SYN scan packets with random sequence numbers
        pkt = Ether()/IP(src=attacker_ip, dst=target_ip)/TCP(
            dport=port, flags="S", seq=random.randint(1000, 9999) + i
        )
        packets.append(pkt)
        
        # RANDOM: Different response patterns each time
        response_chance = random.random()
        if response_chance > 0.85:  # 15% open ports
            resp = Ether()/IP(src=target_ip, dst=attacker_ip)/TCP(
                sport=port, dport=pkt[TCP].sport, flags="SA", seq=random.randint(5000, 9999)
            )
            packets.append(resp)
        elif response_chance > 0.5:  # 35% closed ports
            resp = Ether()/IP(src=target_ip, dst=attacker_ip)/TCP(
                sport=port, dport=pkt[TCP].sport, flags="R", seq=random.randint(6000, 9999)
            )
            packets.append(resp)
    
    packets.extend(generate_normal_traffic(random.randint(5, 15)))
    wrpcap(filename, packets)
    print(f"✅ Generated: {filename} ({len(packets)} packets)")
    return filename

def generate_data_exfiltration(filename=None):
    """Generate data exfiltration attack PCAP - RANDOMIZED"""
    if not filename:
        filename = f"data_exfiltration_{datetime.now().strftime('%H%M%S')}.pcap"
    else:
        filename = ensure_pcap_extension(filename)
    
    print("💾 Generating Data Exfiltration attack...")
    packets = []
    
    # RANDOM: Different internal IP and exfil server each time
    internal_ip = f"192.168.1.{random.randint(100, 200)}"
    exfil_server = f"{random.randint(45, 200)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}"
    
    print(f"   Exfiltrating data from {internal_ip} to {exfil_server}")
    
    # Initial connection with random ports
    src_port = generate_random_port()
    syn_pkt = Ether()/IP(src=internal_ip, dst=exfil_server)/TCP(dport=443, flags="S", sport=src_port)
    packets.append(syn_pkt)
    syn_ack_pkt = Ether()/IP(src=exfil_server, dst=internal_ip)/TCP(sport=443, dport=src_port, flags="SA", seq=random.randint(1000, 5000))
    packets.append(syn_ack_pkt)
    
    # RANDOM: Different number of data packets each time
    num_data_packets = random.randint(30, 70)
    
    # Large data transfers with RANDOM content
    for i in range(num_data_packets):
        data_payload = generate_random_data()
        
        pkt = Ether()/IP(src=internal_ip, dst=exfil_server)/TCP(
            dport=443, sport=src_port, flags="PA", seq=random.randint(100, 500) + i
        )/Raw(load=data_payload)
        packets.append(pkt)
        
        # ACK from server
        ack_pkt = Ether()/IP(src=exfil_server, dst=internal_ip)/TCP(
            sport=443, dport=src_port, flags="A", 
            seq=random.randint(1000, 5000) + i, 
            ack=random.randint(100, 500) + i + len(data_payload)
        )
        packets.append(ack_pkt)
    
    packets.extend(generate_normal_traffic(random.randint(10, 20)))
    wrpcap(filename, packets)
    print(f"✅ Generated: {filename} ({len(packets)} packets)")
    return filename

def generate_dns_tunneling(filename=None):
    """Generate DNS tunneling attack PCAP - RANDOMIZED"""
    if not filename:
        filename = f"dns_tunneling_{datetime.now().strftime('%H%M%S')}.pcap"
    else:
        filename = ensure_pcap_extension(filename)
    
    print("🌐 Generating DNS Tunneling attack...")
    packets = []
    
    # RANDOM: Different internal IP and domain each time
    internal_ip = f"192.168.1.{random.randint(100, 200)}"
    malicious_domain = generate_random_domain()
    
    print(f"   DNS tunneling from {internal_ip} via {malicious_domain}")
    
    # RANDOM: Different number of DNS queries each time
    num_queries = random.randint(25, 60)
    
    # High frequency DNS queries with RANDOM encoded data
    for i in range(num_queries):
        encoded_data = generate_random_encoded_payload()
        tunnel_domain = f"{encoded_data}.{malicious_domain}"
        
        # RANDOM: Mix of query types
        query_type = random.choice(["A", "TXT", "AAAA", "CNAME"]) if i > 5 else "A"
        
        pkt = Ether()/IP(src=internal_ip, dst="8.8.8.8")/UDP(dport=53)/DNS(
            rd=1, 
            qd=DNSQR(qname=tunnel_domain, qtype=query_type)
        )
        packets.append(pkt)
        
        # RANDOM: Some DNS responses
        if random.random() > 0.4:
            resp_pkt = Ether()/IP(src="8.8.8.8", dst=internal_ip)/UDP(sport=53, dport=packets[-1][UDP].sport)/DNS(
                qr=1,
                qd=packets[-1][DNS].qd,
                an=DNSRR(rrname=tunnel_domain, type=query_type, 
                        rdata=f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}" if query_type == "A" else "random_tunnel_data_response")
            )
            packets.append(resp_pkt)
    
    packets.extend(generate_normal_traffic(random.randint(15, 25)))
    wrpcap(filename, packets)
    print(f"✅ Generated: {filename} ({len(packets)} packets)")
    return filename

def generate_suspicious_ports(filename=None):
    """Generate suspicious ports traffic PCAP - RANDOMIZED"""
    if not filename:
        filename = f"suspicious_ports_{datetime.now().strftime('%H%M%S')}.pcap"
    else:
        filename = ensure_pcap_extension(filename)
    
    print("🚨 Generating Suspicious Ports traffic...")
    packets = []
    
    # RANDOM: Different attacker IP each time
    attacker_ip = f"10.1.{random.randint(1, 254)}.{random.randint(1, 254)}"
    target_ips = [f"192.168.1.{random.randint(100, 250)}" for _ in range(3)]
    
    # Known malicious ports (subset selected randomly)
    all_malicious_ports = [
        (4444, "Metasploit/Meterpreter"),
        (5555, "Android ADB/Freak88"),
        (31337, "Back Orifice"),
        (1337, "Elite/Leet"),
        (9999, "Urchin Trojan"),
        (12345, "NetBus"),
        (27374, "SubSeven"),
        (54321, "PCAnywhere"),
        (1234, "Ultors Trojan"),
        (6667, "IRC"),
        (9991, "Backdoor"),
        (10007, "Backdoor"),
        (20000, "Backdoor"),
        (31335, "Backdoor"),
        (60000, "Backdoor")
    ]
    
    # RANDOM: Select different ports each time
    malicious_ports = random.sample(all_malicious_ports, random.randint(6, 12))
    
    print(f"   Generating traffic on {len(malicious_ports)} known malicious ports from {attacker_ip}")
    
    for port, description in malicious_ports:
        target_ip = random.choice(target_ips)
        pkt = Ether()/IP(src=attacker_ip, dst=target_ip)/TCP(dport=port, flags="S", seq=random.randint(1000, 9999))
        packets.append(pkt)
        print(f"      Port {port}: {description}")
        
        # RANDOM: Some UDP traffic
        if random.random() > 0.6:
            udp_pkt = Ether()/IP(src=attacker_ip, dst=target_ip)/UDP(dport=port)/Raw(load=f"malicious_payload_{random.randint(1000,9999)}")
            packets.append(udp_pkt)
    
    packets.extend(generate_normal_traffic(random.randint(20, 30)))
    wrpcap(filename, packets)
    print(f"✅ Generated: {filename} ({len(packets)} packets)")
    return filename

def generate_lateral_movement(filename=None):
    """Generate lateral movement attack PCAP - RANDOMIZED"""
    if not filename:
        filename = f"lateral_movement_{datetime.now().strftime('%H%M%S')}.pcap"
    else:
        filename = ensure_pcap_extension(filename)
    
    print("🔄 Generating Lateral Movement attack...")
    packets = []
    
    # RANDOM: Different network each time
    network_third_octet = random.randint(1, 10)
    internal_net = f"192.168.{network_third_octet}."
    
    admin_protocols = [
        (135, 'TCP', 'DCE/RPC'),
        (139, 'TCP', 'NetBIOS'),
        (445, 'TCP', 'SMB'),
        (3389, 'TCP', 'RDP'),
        (5985, 'TCP', 'WinRM'),
        (5986, 'TCP', 'WinRM SSL'),
        (22, 'TCP', 'SSH'),
        (23, 'TCP', 'Telnet'),
        (21, 'TCP', 'FTP'),
        (25, 'TCP', 'SMTP')
    ]
    
    # RANDOM: Different number of connections
    num_connections = random.randint(20, 40)
    
    print(f"   Simulating internal reconnaissance and lateral movement in network 192.168.{network_third_octet}.0/24")
    
    for i in range(num_connections):
        src_workstation = f"{internal_net}{random.randint(100, 150)}"
        dst_workstation = f"{internal_net}{random.randint(151, 200)}"
        port, proto, service = random.choice(admin_protocols)
        
        if proto == 'TCP':
            pkt = Ether()/IP(src=src_workstation, dst=dst_workstation)/TCP(
                dport=port, flags="S", seq=random.randint(1000, 9999)
            )
        else:
            pkt = Ether()/IP(src=src_workstation, dst=dst_workstation)/UDP(dport=port)
        
        packets.append(pkt)
        print(f"      {src_workstation} -> {dst_workstation} : {service} (port {port})")
    
    packets.extend(generate_normal_traffic(random.randint(25, 35)))
    wrpcap(filename, packets)
    print(f"✅ Generated: {filename} ({len(packets)} packets)")
    return filename

def generate_normal_traffic(num_packets=20):
    """Generate normal background traffic - RANDOMIZED"""
    packets = []
    
    # RANDOM: Different network each time
    network_third_octet = random.randint(1, 10)
    internal_net = f"192.168.{network_third_octet}."
    
    for i in range(num_packets):
        src_ip = f"{internal_net}{random.randint(100, 200)}"
        
        # RANDOM: Mix of protocols and destinations
        if random.random() > 0.5:
            pkt = Ether()/IP(src=src_ip, dst="8.8.8.8")/TCP(
                dport=80, sport=generate_random_port(), flags="S", seq=random.randint(1000, 9999)
            )
        else:
            pkt = Ether()/IP(src=src_ip, dst="1.1.1.1")/TCP(
                dport=443, sport=generate_random_port(), flags="S", seq=random.randint(1000, 9999)
            )
        packets.append(pkt)
        
        # RANDOM: DNS queries
        if i % random.randint(2, 4) == 0:
            domains = ["google.com", "github.com", "microsoft.com", "wikipedia.org", "amazon.com", "facebook.com", "twitter.com"]
            domain = random.choice(domains)
            pkt = Ether()/IP(src=src_ip, dst="8.8.8.8")/UDP(dport=53)/DNS(rd=1, qd=DNSQR(qname=domain))
            packets.append(pkt)
    
    return packets

def generate_normal_only(filename=None):
    """Generate only normal traffic"""
    if not filename:
        filename = f"normal_traffic_{datetime.now().strftime('%H%M%S')}.pcap"
    else:
        filename = ensure_pcap_extension(filename)
    
    print("📊 Generating Normal Traffic Only...")
    # RANDOM: Different packet count each time
    packets = generate_normal_traffic(random.randint(80, 120))
    wrpcap(filename, packets)
    print(f"✅ Generated: {filename} ({len(packets)} packets)")
    return filename

def generate_comprehensive_attack(filename=None):
    """Generate PCAP with all attack types - RANDOMIZED"""
    if not filename:
        filename = f"comprehensive_attack_{datetime.now().strftime('%H%M%S')}.pcap"
    else:
        filename = ensure_pcap_extension(filename)
    
    print("🎪 Generating Comprehensive Attack (all attack types)...")
    
    all_packets = []
    
    # Generate each attack type (they're already randomized)
    print("   Generating port scanning packets...")
    scan_file = generate_port_scanning("temp_scan.pcap")
    all_packets.extend(sniff(offline=scan_file))
    
    print("   Generating data exfiltration packets...")
    exfil_file = generate_data_exfiltration("temp_exfil.pcap")
    all_packets.extend(sniff(offline=exfil_file))
    
    print("   Generating DNS tunneling packets...")
    dns_file = generate_dns_tunneling("temp_dns.pcap")
    all_packets.extend(sniff(offline=dns_file))
    
    print("   Generating suspicious ports packets...")
    suspicious_file = generate_suspicious_ports("temp_suspicious.pcap")
    all_packets.extend(sniff(offline=suspicious_file))
    
    print("   Generating lateral movement packets...")
    lateral_file = generate_lateral_movement("temp_lateral.pcap")
    all_packets.extend(sniff(offline=lateral_file))
    
    # Add normal traffic
    all_packets.extend(generate_normal_traffic(random.randint(40, 60)))
    
    wrpcap(filename, all_packets)
    
    # Cleanup temp files
    for temp_file in ["temp_scan.pcap", "temp_exfil.pcap", "temp_dns.pcap", "temp_suspicious.pcap", "temp_lateral.pcap"]:
        try:
            os.remove(temp_file)
        except:
            pass
    
    print(f"✅ Generated: {filename} ({len(all_packets)} packets)")
    return filename

def custom_configuration():
    """Custom configuration menu"""
    print("\n🔧 Custom Configuration")
    print("="*40)
    print("1. Set custom output directory")
    print("2. Back to main menu")
    
    choice = input("Select option: ").strip()
    
    if choice == '1':
        directory = input("Enter output directory: ").strip()
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Created directory: {directory}")
        return
    
    return

def main():
    """Main interactive menu"""
    print_banner()
    
    while True:
        print_menu()
        choice = input("\n🎯 Select attack type (1-8, 0 to exit): ").strip()
        
        if choice == '0':
            print("👋 Exiting PCAP Generator. Goodbye!")
            break
        elif choice in ['1', '2', '3', '4', '5', '6', '7']:
            custom_name = input("Enter filename (or press Enter for auto-generated): ").strip()
            
            if custom_name:
                # Auto-add .pcap extension if missing
                custom_name = ensure_pcap_extension(custom_name)
            
            if choice == '1':
                filename = generate_port_scanning(custom_name)
            elif choice == '2':
                filename = generate_data_exfiltration(custom_name)
            elif choice == '3':
                filename = generate_dns_tunneling(custom_name)
            elif choice == '4':
                filename = generate_suspicious_ports(custom_name)
            elif choice == '5':
                filename = generate_lateral_movement(custom_name)
            elif choice == '6':
                filename = generate_comprehensive_attack(custom_name)
            elif choice == '7':
                filename = generate_normal_only(custom_name)
        elif choice == '8':
            custom_configuration()
            continue
        else:
            print("❌ Invalid choice! Please select 0-8")
            continue
        
        print(f"\n🎉 Successfully generated: {filename}")
        print("💡 You can now analyze this PCAP with your forensic pipeline!")
        
        cont = input("\n🔄 Generate another PCAP? (y/n): ").strip().lower()
        if cont != 'y':
            print("👋 Exiting PCAP Generator. Goodbye!")
            break

if __name__ == "__main__":
    main()