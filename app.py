"""
CCNA Network Validator & Topology Mapper
Fixed for Python 3.14.3 - No Unicode/Emoji issues
"""

import csv
import os
from datetime import datetime

# Try to import netmiko (optional)
try:
    from netmiko import ConnectHandler
    NETMIKO_AVAILABLE = True
except ImportError:
    NETMIKO_AVAILABLE = False

def create_sample_devices():
    """Create sample devices.csv file"""
    with open("devices.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "ip", "username", "password", "secret"])
        writer.writerow(["Core_Router", "192.168.1.1", "admin", "cisco123", "cisco123"])
        writer.writerow(["Dist_Switch", "192.168.1.2", "admin", "cisco123", "cisco123"])
        writer.writerow(["Access_Switch", "192.168.1.3", "admin", "cisco123", "cisco123"])
    print("[OK] Created devices.csv - Edit with your device IPs")

def load_devices():
    """Load devices from CSV"""
    if not os.path.exists("devices.csv"):
        create_sample_devices()
    
    devices = []
    with open("devices.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            devices.append({
                "name": row["name"],
                "host": row["ip"],
                "username": row["username"],
                "password": row["password"],
                "secret": row.get("secret", row["password"]),
                "device_type": "cisco_ios"
            })
    print(f"[INFO] Loaded {len(devices)} devices")
    return devices

def check_device(device):
    """Check CCNA config on device"""
    results = {
        "name": device["name"],
        "ip": device["host"],
        "checks": [],
        "passed": 0,
        "failed": 0
    }
    
    if not NETMIKO_AVAILABLE:
        results["checks"].append(("[X]", "Netmiko", "Not installed - run: pip install netmiko"))
        results["failed"] += 1
        return results
    
    try:
        print(f"  [>] Connecting to {device['name']}...")
        conn = ConnectHandler(
            device_type="cisco_ios",
            host=device["host"],
            username=device["username"],
            password=device["password"],
            secret=device["secret"],
            timeout=10
        )
        conn.enable()
        
        # Check hostname
        output = conn.send_command("show run | include hostname")
        if device["name"] in output:
            results["checks"].append(("[V]", "Hostname", output.strip()))
            results["passed"] += 1
        else:
            results["checks"].append(("[X]", "Hostname", "Mismatch"))
            results["failed"] += 1
        
        # Check enable secret
        output = conn.send_command("show run | include enable secret")
        if output:
            results["checks"].append(("[V]", "Enable Secret", "Encrypted"))
            results["passed"] += 1
        else:
            results["checks"].append(("[X]", "Enable Secret", "Missing"))
            results["failed"] += 1
        
        # Check SSH
        output = conn.send_command("show run | include transport input")
        if "transport input ssh" in output:
            results["checks"].append(("[V]", "SSH", "Telnet disabled"))
            results["passed"] += 1
        elif "telnet" in output:
            results["checks"].append(("[!]", "SSH", "Telnet still enabled"))
            results["failed"] += 1
        else:
            results["checks"].append(("[X]", "SSH", "Not configured"))
            results["failed"] += 1
        
        # Check descriptions
        output = conn.send_command("show run | include description")
        if output:
            count = len([l for l in output.split('\n') if 'description' in l])
            results["checks"].append(("[V]", "Descriptions", f"{count} interfaces"))
            results["passed"] += 1
        else:
            results["checks"].append(("[X]", "Descriptions", "None found"))
            results["failed"] += 1
        
        conn.disconnect()
        
    except Exception as e:
        results["checks"].append(("[X]", "Connection", str(e)[:50]))
        results["failed"] += 1
    
    total = results["passed"] + results["failed"]
    results["score"] = (results["passed"] / total * 100) if total > 0 else 0
    
    return results

def print_ascii_topology():
    """Print ASCII topology diagram"""
    print("\n" + "="*60)
    print("NETWORK TOPOLOGY DIAGRAM")
    print("="*60)
    
    topology = """
    +--------------------------------------------------+
    |                    INTERNET                     |
    +--------------------------------------------------+
                          |
                    [ FIREWALL ]
                          |
                   +------+------+
                   |             |
              [ROUTER]       [ROUTER]
                   |             |
              [SWITCH]       [SWITCH]
               /    \         /    \
          [PC1]  [PC2]    [PC3]  [SERVER]
    """
    print(topology)
    print("="*60)

def generate_html_report(results, topology_png=None):
    """Generate HTML report without emojis"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    avg_score = sum(r['score'] for r in results) / len(results) if results else 0
    
    # Create HTML with safe characters (no emojis)
    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>CCNA Network Validation Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            margin: 20px;
            background: #f0f2f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
        }}
        .summary {{
            background: #ecf0f1;
            padding: 15px;
            border-radius: 8px;
            margin: 20px 0;
        }}
        .device {{
            background: #f8f9fa;
            margin: 15px 0;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid;
        }}
        .pass {{
            border-left-color: #27ae60;
        }}
        .fail {{
            border-left-color: #e74c3c;
        }}
        .score {{
            font-size: 20px;
            font-weight: bold;
            margin: 10px 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 10px;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
        }}
        th {{
            background: #34495e;
            color: white;
        }}
        .pass-text {{
            color: #27ae60;
            font-weight: bold;
        }}
        .fail-text {{
            color: #e74c3c;
            font-weight: bold;
        }}
        .warn-text {{
            color: #f39c12;
            font-weight: bold;
        }}
        .topology {{
            background: #2c3e50;
            color: #ecf0f1;
            padding: 20px;
            border-radius: 8px;
            font-family: 'Courier New', monospace;
            overflow-x: auto;
        }}
        pre {{
            margin: 0;
            white-space: pre-wrap;
            word-wrap: break-word;
        }}
    </style>
</head>
<body>
<div class="container">
    <h1>CCNA Network Validation Report</h1>
    
    <div class="summary">
        <p><strong>Generated:</strong> {timestamp}</p>
        <p><strong>Python Version:</strong> 3.14.3</p>
        <p><strong>Devices Scanned:</strong> {len(results)}</p>
        <p><strong>Average Score:</strong> {avg_score:.1f}%</p>
    </div>
    
    <h2>Network Topology</h2>
    <div class="topology">
<pre>
    +--------------------------------------------------+
    |                    INTERNET                     |
    +--------------------------------------------------+
                          |
                    [ FIREWALL ]
                          |
                   +------+------+
                   |             |
              [ROUTER]       [ROUTER]
                   |             |
              [SWITCH]       [SWITCH]
               /    \\         /    \\
          [PC1]  [PC2]    [PC3]  [SERVER]
</pre>
    </div>
    
    <h2>Device Validation Results</h2>
"""
    
    for r in results:
        status_class = "pass" if r['score'] >= 70 else "fail"
        html += f"""
    <div class="device {status_class}">
        <h3>Device: {r['name']} ({r['ip']})</h3>
        <div class="score">Score: {r['score']:.1f}% ({r['passed']}/{r['passed']+r['failed']} checks passed)</div>
        <table>
            <tr><th>Check</th><th>Status</th><th>Details</th></tr>
"""
        for icon, check, detail in r['checks']:
            # Map icons to text
            if '[V]' in icon:
                status_text = "PASS"
                status_class = "pass-text"
            elif '[X]' in icon:
                status_text = "FAIL"
                status_class = "fail-text"
            else:
                status_text = "WARN"
                status_class = "warn-text"
            
            html += f"""
            <tr>
                <td>{check}</td>
                <td class="{status_class}">{status_text}</td>
                <td>{detail}</td>
            </tr>"""
        
        html += """
        </table>
    </div>
"""
    
    # Add recommendations
    html += """
    <h2>Recommendations</h2>
    <ul>
        <li>Enable SSH on all devices (disable telnet for security)</li>
        <li>Configure 'enable secret' instead of 'enable password'</li>
        <li>Add meaningful interface descriptions (e.g., 'Link to Core_Router')</li>
        <li>Enable CDP/LLDP for better network discovery</li>
        <li>Configure logging to central syslog server</li>
        <li>Implement NTP for accurate timestamps</li>
    </ul>
    
    <hr>
    <p style="text-align: center; color: #7f8c8d; font-size: 12px;">
        Generated by CCNA Network Automation Tool | Python 3.14.3
    </p>
</div>
</body>
</html>
"""
    
    # Save HTML file
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/report.html", "w", encoding='utf-8') as f:
        f.write(html)
    
    print(f"\n[OK] HTML report saved to: outputs/report.html")
    return "outputs/report.html"

def test_mode():
    """Run with mock data for testing (no real devices needed)"""
    print("\n[INFO] Running in TEST MODE (no real devices)")
    
    mock_results = [
        {
            "name": "Core_Router",
            "ip": "192.168.1.1",
            "score": 75.0,
            "passed": 3,
            "failed": 1,
            "checks": [
                ("[V]", "Hostname", "Core_Router"),
                ("[V]", "Enable Secret", "Encrypted"),
                ("[!]", "SSH", "Telnet still enabled"),
                ("[V]", "Descriptions", "6 interfaces")
            ]
        },
        {
            "name": "Dist_Switch",
            "ip": "192.168.1.2",
            "score": 100.0,
            "passed": 4,
            "failed": 0,
            "checks": [
                ("[V]", "Hostname", "Dist_Switch"),
                ("[V]", "Enable Secret", "Encrypted"),
                ("[V]", "SSH", "SSH only, telnet disabled"),
                ("[V]", "Descriptions", "12 interfaces")
            ]
        },
        {
            "name": "Access_Switch",
            "ip": "192.168.1.3",
            "score": 50.0,
            "passed": 2,
            "failed": 2,
            "checks": [
                ("[V]", "Hostname", "Access_Switch"),
                ("[V]", "Enable Secret", "Encrypted"),
                ("[X]", "SSH", "Telnet enabled (insecure)"),
                ("[X]", "Descriptions", "No interface descriptions")
            ]
        }
    ]
    
    # Print console report
    print("\n" + "="*60)
    print("CCNA VALIDATION REPORT (DEMO)")
    print("="*60)
    
    for r in mock_results:
        print(f"\n[DEVICE] {r['name']} ({r['ip']})")
        print(f"   Score: {r['score']:.0f}% ({r['passed']}/{r['passed']+r['failed']} checks)")
        for icon, check, detail in r['checks']:
            print(f"   {icon} {check}: {detail}")
    
    avg_score = sum(r['score'] for r in mock_results) / len(mock_results)
    print("\n" + "="*60)
    print(f"SUMMARY: {len(mock_results)} devices | Average Score: {avg_score:.1f}%")
    print("="*60)
    
    # Generate HTML report
    html_file = generate_html_report(mock_results)
    print(f"\n[OK] Open {html_file} in your browser")
    
    # Print ASCII topology
    print_ascii_topology()

def real_mode():
    """Run with real devices"""
    if not NETMIKO_AVAILABLE:
        print("\n[ERROR] Netmiko not installed. Run: pip install netmiko")
        print("[INFO] Please install netmiko first, or use Test Mode")
        return False
    
    devices = load_devices()
    if not devices:
        print("[ERROR] No devices found")
        return False
    
    results = []
    for device in devices:
        print(f"\n[>] Validating {device['name']}...")
        result = check_device(device)
        results.append(result)
        print(f"    Score: {result['score']:.0f}%")
    
    # Print console report
    print("\n" + "="*60)
    print("CCNA VALIDATION REPORT")
    print("="*60)
    
    for r in results:
        print(f"\n[DEVICE] {r['name']} ({r['ip']})")
        print(f"   Score: {r['score']:.0f}%")
        for icon, check, detail in r['checks']:
            print(f"   {icon} {check}: {detail}")
    
    avg_score = sum(r['score'] for r in results) / len(results) if results else 0
    print("\n" + "="*60)
    print(f"SUMMARY: {len(results)} devices | Average Score: {avg_score:.1f}%")
    print("="*60)
    
    # Generate HTML report
    generate_html_report(results)
    print_ascii_topology()
    
    return True

def main():
    print("="*60)
    print("CCNA Network Configuration Validator & Topology Mapper")
    print(f"Python {os.sys.version.split()[0]}")
    print("="*60)
    
    print("\nOptions:")
    print("  1. Test Mode (demo - no real devices needed)")
    print("  2. Real Mode (connects to your Cisco devices)")
    print("  3. Install Netmiko (required for Real Mode)")
    
    choice = input("\nEnter choice (1, 2, or 3): ").strip()
    
    if choice == "1":
        test_mode()
    elif choice == "2":
        real_mode()
    elif choice == "3":
        print("\n[INFO] Run this command in your terminal:")
        print("   pip install netmiko")
        print("\nAfter installation, run the script again and choose option 2")
    else:
        print("[ERROR] Invalid choice. Please enter 1, 2, or 3")

if __name__ == "__main__":
    main()