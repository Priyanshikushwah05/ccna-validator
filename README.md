# CCNA Network Configuration Validator & Topology Mapper

A Python-based network automation project that connects to Cisco devices via SSH, validates essential CCNA configuration best practices, and generates compliance reports. The project demonstrates practical networking knowledge combined with Python automation skills.

---

## Overview

Network administrators often spend significant time manually checking device configurations to ensure security and compliance. This project automates that process by connecting to Cisco routers and switches, validating key configuration standards, and generating easy-to-understand reports.

The tool is designed as a practical networking automation project for CCNA students, aspiring Network Engineers, and IT professionals.

---

## Features

- Connects to Cisco devices using SSH
- Supports multiple devices through CSV inventory
- Validates common CCNA configuration standards
- Generates compliance scores and reports
- Creates simple network topology mappings
- Provides detailed validation results
- Includes test mode for demonstrations and learning
- Handles connection and configuration errors gracefully

---

## Configuration Checks

The validator performs the following checks:

### Security Checks
- Enable Secret Configuration
- SSH Configuration
- Telnet Access Restrictions

### Device Management Checks
- Hostname Configuration
- Interface Descriptions
- CDP/LLDP Discovery Settings

### Network Documentation Checks
- Interface Documentation
- Neighbor Discovery Information

---

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core Programming Language |
| Netmiko | SSH Network Automation |
| Cisco IOS | Network Devices |
| CSV | Device Inventory Management |
| HTML/CSS | Report Generation |

---

## Project Structure

```text
ccna-network-validator/
│
├── validator.py
├── devices.csv
├── reports/
├── topology/
├── templates/
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Priyanshikushwah05/ccna-network-validator.git
cd ccna-network-validator
```

### 2. Install Dependencies

```bash
pip install netmiko
```

### 3. Verify Installation

```bash
python -c "import netmiko; print('Netmiko Installed Successfully')"
```

---

## Usage

### Configure Device Inventory

Create a `devices.csv` file:

```csv
ip,device_type,username,password
192.168.1.1,cisco_ios,admin,password
192.168.1.2,cisco_ios,admin,password
```

### Run the Validator

```bash
python validator.py
```

---

## Sample Output

```text
=================================================
CCNA Network Configuration Validator
=================================================

Validating Core_Router...

Score: 100%

✓ Hostname Configured
✓ Enable Secret Encrypted
✓ SSH Enabled
✓ Interface Descriptions Present

=================================================
SUMMARY
=================================================

Devices Scanned: 2
Average Compliance Score: 87.5%
```

---

## Skills Demonstrated

This project showcases:

- Network Automation
- Cisco Device Management
- SSH Connectivity
- Python Programming
- CCNA Concepts
- Network Security Validation
- Report Generation
- Troubleshooting & Error Handling

---

## Learning Outcomes

Through this project, I gained hands-on experience with:

- Automating network administration tasks
- Working with Cisco device configurations
- Building scalable Python scripts
- Implementing SSH-based device communication
- Generating automated compliance reports

---

## Future Enhancements

- Web Dashboard
- PDF Report Generation
- SNMP Monitoring
- Multi-Vendor Device Support
- Network Visualization Graphs
- Email Report Notifications

---

## Author

### Priyanshi Kushwah

ECE Student | CCNA Aspirant | Networking & Cloud Enthusiast

GitHub: https://github.com/Priyanshikushwah05

---

## License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project for educational purposes.