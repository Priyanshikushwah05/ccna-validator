import subprocess
import ipaddress
from concurrent.futures import ThreadPoolExecutor

def ping_host(ip):
    """Ping a single host to check if alive"""
    try:
        result = subprocess.run(
            ['ping', '-n', '1', '-w', '1000', ip],  # Windows
            capture_output=True, 
            text=True,
            timeout=2
        )
        return ip if "Reply" in result.stdout or "ttl" in result.stdout.lower() else None
    except:
        return None

def discover_devices(network_cidr="192.168.1.0/24"):
    """Discover live devices in network range"""
    network = ipaddress.ip_network(network_cidr, strict=False)
    alive_ips = []
    
    print(f"🔍 Scanning {network_cidr} for live devices...")
    
    with ThreadPoolExecutor(max_workers=50) as executor:
        results = executor.map(ping_host, [str(ip) for ip in network.hosts()])
        alive_ips = [ip for ip in results if ip]
    
    print(f"✅ Found {len(alive_ips)} live devices")
    return alive_ips

def identify_device_type(hostname, cdp_output=""):
    """Identify device type from hostname or CDP"""
    hostname = hostname.lower()
    if 'router' in hostname or 'rtr' in hostname:
        return "Router"
    elif 'switch' in hostname or 'sw' in hostname:
        return "Switch"
    elif 'firewall' in hostname or 'fw' in hostname:
        return "Firewall"
    elif 'ap' in hostname or 'access' in hostname:
        return "Access Point"
    else:
        return "Unknown"

if __name__ == "__main__":
    # Test discovery
    devices = discover_devices("192.168.1.0/24")
    print(f"Discovered devices: {devices}")