
<a id="readme-top"></a>


<!-- PROJECT -->

<br />
<div align="center">

<h1 align="center">🛡️PCAP Attack Simulation Generator</h1>

  <p align="center">
      An interactive PCAP generator that creates realistic network traffic.</br>
      Related Project - use this in <a href="https://github.com/ryberts/pcap-attack-generator">Advanced Netowrk Forensic Pipeline</a>
    <br />
    </a>
    &middot;
    <a href="https://github.com/ryberts/advanced-network-forensics-pipeline-cmd/issues">Report Bug or Request a Feature</a>

  </p>
</div>

<!-- TABLE OF CONTENTS a dropdown hidden TOC -->

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built">Built With</a></li>
        <li><a href="#🛑-attack-simulations">Features</a></li>
      </ul>
    </li>
    <li>
      <a href="#quick-start">Quick Start</a>
      <ul>
        <li><a href="#usage-examples">Usage Examples</a></li>
        <li><a href="#installation">Installation</a></li>
      </ul>
    </li>
    <li><a href="#attack-details">Attack Details</a></li>
    <li><a href="#sample-generated-traffic">Sample Traffic Generated</a></li>
    <li><a href="#integration-with-forensics-pipeline">Related Project - Advanced Network Forensic Pipeline</a></li>
    <li><a href="#randomization-features">Randomization Features</a></li>
    <li><a href="#acknowledgements">Acknowledgements</a></li>
  </ol>
</details>

<!-- CODESPACES  -->

## Live Demo

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/ryberts/pcap-attack-generator)


<!-- ABOUT THE PROJECT  -->

## About The Project

A standalone interactive PCAP generator that creates realistic network traffic with various attack patterns for testing security tools and forensic pipelines. Perfect for testing the [Advanced Network Forensics Pipeline CLI or App - See Repo](https://github.com/ryberts/advanced-network-forensics-pipeline-cmd) when you don't have real PCAP captures.


<!-- FEATURES -->

### 🛑 Attack Simulations
- **🎯 Port Scanning** (T1046) - NMAP-style SYN scans with randomized targets
- **💾 Data Exfiltration** (T1041) - Large data transfers to suspicious external IPs
- **🌐 DNS Tunneling** (T1071.004) - Encoded DNS queries for covert communication
- **🚨 Suspicious Ports** (T1571) - Traffic on known malicious port database
- **🔄 Lateral Movement** (T1021) - Internal reconnaissance using admin protocols

### 🎲 Randomization Engine
- **Different IP ranges** each execution
- **Random port selection** and sequences
- **Varied payload content** and sizes
- **Multiple malicious domains** and encodings
- **Realistic timing** and traffic patterns

### 📁 Output Options
- **Auto-naming** with timestamps
- **Custom filenames** supported
- **Automatic .pcap extension**
- **Mixed attack traffic** with normal background
  
<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- QUICK START -->

##  Quick Start

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/ryberts/pcap-attack-generator.git
cd pcap-attack-generator
```

2. **Install dependencies**
```bash
pip install scapy
```

3. **Run the generator**
```bash
python pcap_attack_generator.py
```

### Usage Examples

#### Interactive Menu
```bash
python pcap_attack_generator.py

# Sample output:
╔══════════════════════════════════════════════════════════════╗
║                PCAP ATTACK SIMULATION GENERATOR              ║
╚══════════════════════════════════════════════════════════════╝

============================================================
           🛡️ SELECT ATTACK TYPE TO GENERATE
============================================================
1. 🎯 Port Scanning (T1046)
2. 💾 Data Exfiltration (T1041)
3. 🌐 DNS Tunneling (T1071.004)
4. 🚨 Suspicious Ports (T1571)
5. 🔄 Lateral Movement (T1021)
6. 🎪 Comprehensive Attack (All Types)
7. 📊 Normal Traffic Only (Baseline)
0. ❌ Exit
============================================================

🎯 Select attack type (1-7, 0 to exit): 1
```

#### Filename Options
```
Enter filename (or press Enter for auto-generated): 
• Press Enter → port_scanning_143022.pcap (auto-generated)
• Type "test" → test.pcap (auto-adds .pcap extension)
• Type "scan.pcap" → scan.pcap (keeps as-is)
```
<p align="right">(<a href="#readme-top">back to top</a>)</p>

##  Attack Details

### 1. Port Scanning (T1046)
- **Pattern**: Rapid SYN packets to multiple ports
- **Randomization**: Different IP ranges, port sequences, scan speeds
- **Detection**: Connection rate analysis, sequential port access

### 2. Data Exfiltration (T1041)
- **Pattern**: Large HTTPS transfers to external IPs
- **Randomization**: Varied payload types, sizes, destination IPs
- **Detection**: Volume analysis, suspicious destinations

### 3. DNS Tunneling (T1071.004)
- **Pattern**: Base64-encoded subdomains, high query frequency
- **Randomization**: Multiple domains, query types, encoded data
- **Detection**: Query pattern analysis, unusual subdomain lengths

### 4. Suspicious Ports (T1571)
- **Pattern**: Connections to known malicious ports
- **Ports**: 4444 (Metasploit), 31337 (Back Orifice), 1337 (Elite), etc.
- **Detection**: Known malicious port database matching

### 5. Lateral Movement (T1021)
- **Pattern**: Internal workstation-to-workstation admin protocols
- **Protocols**: RDP (3389), SMB (445), WinRM (5985), SSH (22), etc.
- **Detection**: Internal admin protocol analysis
  
<p align="right">(<a href="#readme-top">back to top</a>)</p>

##  Sample Generated Traffic

### Port Scanning Example
```
🔍 Generating Port Scanning attack...
   Scanning 184 ports from 10.1.47.203 to 192.168.3.142
   Port range: 80-664
✅ Generated: port_scanning_143022.pcap (428 packets)
```

### DNS Tunneling Example
```
🌐 Generating DNS Tunneling attack...
   DNS tunneling from 192.168.1.183 via stealth-tunnel.io
✅ Generated: dns_tunneling_143125.pcap (87 packets)
```
<p align="right">(<a href="#readme-top">back to top</a>)</p>

##  Integration with Forensics Pipeline

###  Related Project

This tool is designed to work with the **[Advanced Network Forensics Pipeline](https://github.com/ryberts/network-forensics-pipeline-cmd)** - a professional-grade network traffic analysis and threat detection system.

### Testing the Advanced Network Forensics Pipeline
```bash
# 1. Generate test PCAP
python pcap_attack_generator.py
# Choose: 3 (DNS Tunneling)
# Filename: test_dns.pcap

# 2. Analyze with forensics pipeline
python forensics_pipeline.py --file test_dns.pcap --verbose

# 3. Check detection results
```

### Expected Detections

- ✅ Port Scanning → Connection rate alerts
- ✅ Data Exfiltration → Volume threshold alerts  
- ✅ DNS Tunneling → Query pattern detection
- ✅ Suspicious Ports → Known port database matches
- ✅ Lateral Movement → Internal protocol analysis

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Randomization Features

### Every Run is Different
- **IP Addresses**: `10.1.x.x`, `192.168.x.x` ranges
- **Port Ranges**: Variable start/end points
- **Payload Content**: Random data patterns
- **Timing**: Realistic packet intervals
- **Domains**: Multiple malicious domain rotations

### Consistent Attack Patterns
While randomized, each attack maintains:
- Realistic attack signatures
- Proper protocol behavior
- Detectable patterns for security tools
- MITRE ATT&CK technique alignment

<p align="right">(<a href="#readme-top">back to top</a>)</p>

##  License

MIT License - feel free to use in your security testing and research.

##  Acknowledgements

- **Scapy** - Powerful packet manipulation library
- **MITRE ATT&CK** - Framework for attack classification
- **Security Community** - For continuous testing methodologies

---

<div align="center">

**Perfect for testing security tools and forensic pipelines!**

*"If you know the enemy and know yourself, you need not fear the result of a hundred battles."* - Sun Tzu

</div>

---

**⭐ Star this repo if it helps your security testing!**

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Responsible Usage

This tool is intended for:
- 🛡️ **Security Tool Testing** - Validating detection capabilities
- 🔬 **Research & Education** - Learning network attack patterns
- 🎓 **Training & Exercises** - Security team skill development

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Built

<a id="built-with"></a>

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Scapy](https://img.shields.io/badge/Scapy-2.5%2B-orange)
![Standalone](https://img.shields.io/badge/Standalone-✓-green)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- CONTACT -->

## Contact

 [![LinkedIn][linkedin-shield]][linkedin-url]  

email: ryanbertulfo@gmail.com

Project Link: [Click Here!](https://github.com/github_username/repo_name)

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- MARKDOWN LINKS & IMAGES -->
[linkedin-shield]: https://img.shields.io/badge/Ryan_Bertulfo-LinkedIn-blue?logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0Ij48cGF0aCBkPSJNMCAwdjI0aDI0di0yNGgtMjR6bTggMTloLTN2LTExaDN2MTF6bS0xLjUtMTIuMjY4Yy0uOTY2IDAtMS43NS0uNzktMS43NS0xLjc2NHMuNzg0LTEuNzY0IDEuNzUtMS43NjQgMS43NS43OSAxLjc1IDEuNzY0LS43ODMgMS43NjQtMS43NSAxLjc2NHptMTMuNSAxMi4yNjhoLTN2LTUuNjA0YzAtMy4zNjgtNC0zLjExMy00IDB2NS42MDRoLTN2LTExaDN2MS43NjVjMS4zOTctMi41ODYgNy0yLjc3NyA3IDIuNDc2djYuNzU5eiIvPjwvc3ZnPg==

[linkedin-url]: https://www.linkedin.com/in/ryberts/