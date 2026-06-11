from graphviz import Digraph
import json

def create_network_diagram(devices, connections):
    """
    Generate a visual network topology using Graphviz
    devices: list of device dicts with name, type, ip
    connections: list of (device1, device2) tuples
    """
    
    # Color coding by device type
    device_colors = {
        "Router": "#FF6B6B",  # Red
        "Switch": "#4ECDC4",   # Teal
        "Firewall": "#FFE66D", # Yellow
        "Access Point": "#95E77E", # Green
        "Unknown": "#D3D3D3"   # Gray
    }
    
    # Create directed graph
    dot = Digraph(comment='Network Topology', format='png')
    dot.attr(rankdir='TB', splines='ortho', nodesep='0.5', ranksep='0.7')
    
    # Add nodes (devices)
    for device in devices:
        color = device_colors.get(device.get("type", "Unknown"), "#D3D3D3")
        label = f"{device['name']}\n{device.get('ip', 'N/A')}\n({device.get('type', 'Unknown')})"
        
        dot.node(device['id'], 
                label, 
                shape='box',
                style='filled',
                fillcolor=color,
                fontname='Arial',
                fontsize='11')
    
    # Add edges (connections)
    for conn in connections:
        dot.edge(conn[0], conn[1], arrowhead='none', penwidth='1.5')
    
    # Render to file
    output_file = dot.render('outputs/topology', view=False)
    print(f"📊 Topology diagram saved to: outputs/topology.png")
    return output_file

def discover_connections_via_cdp(devices_info):
    """Discover connections using CDP neighbors"""
    connections = []
    
    for device in devices_info:
        try:
            from netmiko import ConnectHandler
            conn = ConnectHandler(**device)
            conn.enable()
            
            cdp_output = conn.send_command("show cdp neighbors detail")
            
            # Parse CDP output (simplified)
            lines = cdp_output.split('\n')
            current_neighbor = None
            
            for line in lines:
                if 'Device ID:' in line:
                    current_neighbor = line.split('Device ID:')[1].strip()
                elif 'IP address:' in line and current_neighbor:
                    ip = line.split('IP address:')[1].strip()
                    if ip:
                        connections.append((device['name'], current_neighbor))
                    current_neighbor = None
            
            conn.disconnect()
        except:
            pass
    
    return connections

# Mock data for testing (no real devices needed)
if __name__ == "__main__":
    test_devices = [
        {"id": "R1", "name": "Core_Router", "type": "Router", "ip": "192.168.1.1"},
        {"id": "SW1", "name": "Main_Switch", "type": "Switch", "ip": "192.168.1.2"},
        {"id": "SW2", "name": "Access_Switch", "type": "Switch", "ip": "192.168.1.3"},
        {"id": "FW1", "name": "Firewall", "type": "Firewall", "ip": "192.168.1.254"},
        {"id": "AP1", "name": "Wifi_AP", "type": "Access Point", "ip": "192.168.1.100"}
    ]
    
    test_connections = [
        ("R1", "FW1"),
        ("R1", "SW1"),
        ("SW1", "SW2"),
        ("SW1", "AP1")
    ]
    
    create_network_diagram(test_devices, test_connections)