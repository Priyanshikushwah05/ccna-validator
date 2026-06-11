from netmiko import ConnectHandler

def check_ccna_best_practices(device_info):
    """Validate CCNA-level configuration checks"""
    
    results = {
        "device": device_info["name"],
        "checks": [],
        "passed": 0,
        "failed": 0
    }
    
    try:
        connection = ConnectHandler(**device_info)
        connection.enable()
        
        # Check 1: Hostname configured
        hostname = connection.send_command("show run | include hostname")
        if "hostname" in hostname:
            results["checks"].append({"check": "Hostname configured", "status": "✅ PASS", "detail": hostname})
            results["passed"] += 1
        else:
            results["checks"].append({"check": "Hostname configured", "status": "❌ FAIL", "detail": "Missing hostname"})
            results["failed"] += 1
        
        # Check 2: Enable secret configured (not just enable password)
        enable_secret = connection.send_command("show run | include enable secret")
        if enable_secret and "enable secret" in enable_secret:
            results["checks"].append({"check": "Enable secret (encrypted)", "status": "✅ PASS", "detail": "Type 5 encryption"})
            results["passed"] += 1
        else:
            results["checks"].append({"check": "Enable secret (encrypted)", "status": "❌ FAIL", "detail": "Use 'enable secret' instead of 'enable password'"})
            results["failed"] += 1
        
        # Check 3: SSH enabled (not just telnet)
        ssh_config = connection.send_command("show run | include transport input ssh")
        if "transport input ssh" in ssh_config:
            results["checks"].append({"check": "SSH enabled", "status": "✅ PASS", "detail": "Telnet disabled"})
            results["passed"] += 1
        else:
            results["checks"].append({"check": "SSH enabled", "status": "⚠️ WARNING", "detail": "Telnet still allowed"})
            results["failed"] += 1
        
        # Check 4: Logging configured
        logging = connection.send_command("show run | include logging")
        if logging and "logging" in logging:
            results["checks"].append({"check": "Syslog configured", "status": "✅ PASS", "detail": "Logging enabled"})
            results["passed"] += 1
        else:
            results["checks"].append({"check": "Syslog configured", "status": "⚠️ WARNING", "detail": "No logging configuration"})
            results["failed"] += 1
        
        # Check 5: Interface descriptions (CCNA best practice)
        interfaces_with_desc = connection.send_command("show run | include description")
        if interfaces_with_desc:
            desc_count = len([line for line in interfaces_with_desc.split('\n') if 'description' in line])
            results["checks"].append({"check": "Interface descriptions", "status": "✅ PASS", "detail": f"{desc_count} interfaces have descriptions"})
            results["passed"] += 1
        else:
            results["checks"].append({"check": "Interface descriptions", "status": "❌ FAIL", "detail": "No interface descriptions found"})
            results["failed"] += 1
        
        # Check 6: CDP/LLDP enabled (for topology discovery)
        cdp = connection.send_command("show cdp neighbors | include total")
        if "total" in cdp.lower():
            results["checks"].append({"check": "CDP enabled", "status": "✅ PASS", "detail": "Good for topology discovery"})
            results["passed"] += 1
        else:
            results["checks"].append({"check": "CDP enabled", "status": "⚠️ WARNING", "detail": "Enable CDP/LLDP for better visibility"})
            results["failed"] += 1
        
        connection.disconnect()
        
    except Exception as e:
        results["checks"].append({"check": "Connection", "status": "❌ ERROR", "detail": str(e)})
        results["failed"] += 1
    
    # Calculate score
    total = results["passed"] + results["failed"]
    results["score"] = (results["passed"] / total * 100) if total > 0 else 0
    
    return results

# Example usage
if __name__ == "__main__":
    sample_device = {
        "device_type": "cisco_ios",
        "host": "192.168.1.1",
        "username": "admin",
        "password": "cisco123",
        "secret": "cisco123",
        "name": "Core_Router"
    }
    
    result = check_ccna_best_practices(sample_device)
    print(f"\n📊 Validation Report for {result['device']}")
    print(f"Score: {result['score']:.1f}% ({result['passed']}/{result['passed']+result['failed']} checks passed)")
    for check in result['checks']:
        print(f"{check['status']} - {check['check']}: {check['detail']}")