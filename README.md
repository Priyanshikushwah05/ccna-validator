# CCNA Network Configuration Validator & Topology Mapper

[![Python Version](https://img.shields.io/badge/python-3.14%2B-blue.svg)](https://python.org)
[![Netmiko](https://img.shields.io/badge/netmiko-4.3.0-green.svg)](https://github.com/ktbyers/netmiko)
[![License](https://img.shields.io/badge/license-MIT-orange.svg)](LICENSE)

##  Project Overview

A Python-based network automation tool that connects to Cisco devices via SSH, validates CCNA best practices, and generates professional compliance reports. Perfect for network engineers studying for CCNA or managing small to medium networks.

### What This Tool Does:
-  Connects to live Cisco routers/switches over SSH
-  Validates CCNA-level configuration best practices
-  Generates HTML reports with pass/fail scoring
-  Creates ASCII network topology diagrams
-  Supports CSV-based device inventory

### Why I Built This:
As a CCNA candidate/network engineer, I needed to:
- Automate manual configuration audits across multiple devices
- Ensure consistent security standards (SSH, enable secret)
- Track compliance without logging into each device manually
- Build a portfolio project demonstrating Python + Networking skills

##  Features

| Feature | Description |
|---------|-------------|
| **Multi-Device Support** | Scan unlimited devices from CSV inventory |
| **SSH Automation** | Netmiko-based secure connections |
| **CCNA Validation** | Checks: hostname, enable secret, SSH config, interface descriptions |
| **HTML Reports** | Professional formatted reports with scoring |
| **ASCII Topology** | Visual network diagram in console |
| **Test Mode** | Demo mode without real devices |
| **Error Handling** | Graceful failure with detailed messages |

##  Validation Checks Performed

| Check | CCNA Best Practice | Why It Matters |
|-------|-------------------|----------------|
| **Hostname** | Unique device identifier | Prevents configuration confusion |
| **Enable Secret** | Type 5 encrypted password | More secure than enable password |
| **SSH Transport** | `transport input ssh` | Prevents insecure telnet access |
| **Interface Descriptions** | Documented connections | Helps troubleshooting |
| **CDP/LLDP** | Neighbor discovery | Aids network mapping |

##  Technology Stack
┌─────────────────────────────────────────────────────┐
│ Your Computer │
├─────────────────────────────────────────────────────┤
│ Python 3.14+ │
│ ├── Netmiko (SSH automation) │
│ ├── CSV (device inventory) │
│ └── HTML/CSS (report generation) │
├─────────────────────────────────────────────────────┤
│ SSH (Port 22) │
└─────────────────┬───────────────────────────────────┘
│
┌─────────────┼─────────────┐
▼ ▼ ▼
┌───────┐ ┌───────┐ ┌───────┐
│Router │ │Switch │ │Firewall│
│Cisco │ │Cisco │ │Cisco │
└───────┘ └───────┘ └───────┘

text

##  Installation

### Prerequisites
- Windows 10/11, Linux, or macOS
- Python 3.8 or higher
- Network access to Cisco devices (SSH enabled)
- Cisco devices with SSH configured

### Step 1: Install Python Dependencies

```bash
# Install required package
pip install netmiko

# Verify installation
python -c "import netmiko; print('Netmiko OK')"

### Sample output
============================================================
CCNA Network Configuration Validator & Topology Mapper
Python 3.14.3
============================================================

[>] Validating Core_Router...
    Score: 100%

[>] Validating Distribution_Switch...
    Score: 75%

============================================================
CCNA VALIDATION REPORT
============================================================

[DEVICE] Core_Router (192.168.1.1)
   Score: 100% (4/4 checks)
   [V] Hostname: Core_Router
   [V] Enable Secret: Encrypted
   [V] SSH: Telnet disabled
   [V] Descriptions: 6 interfaces

============================================================
SUMMARY: 2 devices | Average Score: 87.5%
============================================================

##  Author

**Priyanshi Kushwah**

ECE Student | CCNA Aspirant | Networking & Cloud Enthusiast

- GitHub: https://github.com/Priyanshikushwah05