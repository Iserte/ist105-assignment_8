from django.shortcuts import render
from .forms import NetworkForm
from .models import Lease
from datetime import datetime
import re

lease_table = {}

def validate_mac(mac):
    return re.match(r'^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$', mac)

def mac_to_bytes(mac):
    return [int(b, 16) for b in mac.split(":")]

def generate_ipv4(mac):
    last_byte = mac_to_bytes(mac)[-1]
    return f"192.168.1.{10 + last_byte % 245}"

def generate_ipv6(mac):
    mac_bytes = mac_to_bytes(mac)
    mac_bytes[0] ^= 0b00000010
    eui64 = mac_bytes[:3] + [0xFF, 0xFE] + mac_bytes[3:]
    return "2001:db8::{:02x}{:02x}:{:02x}ff:fe{:02x}:{:02x}{:02x}".format(*eui64)

def submit_request(request):
    if request.method == 'POST':
        form = NetworkForm(request.POST)
        if form.is_valid():
            mac = form.cleaned_data['mac_address']
            dhcp = form.cleaned_data['dhcp_version']
            if not validate_mac(mac):
                return render(request, 'form.html', {'form': form, 'error': 'Invalid MAC format'})

            lease_time = "3600 seconds"
            timestamp = datetime.utcnow()

            if mac in lease_table:
                assigned_ip = lease_table[mac]
            else:
                assigned_ip = generate_ipv4(mac) if dhcp == 'DHCPv4' else generate_ipv6(mac)
                lease_table[mac] = assigned_ip

            Lease.objects.create(
                mac_address=mac,
                dhcp_version=dhcp,
                assigned_ip=assigned_ip,
                lease_time=lease_time,
                timestamp=timestamp
            )

            return render(request, 'form.html', {
                'form': form,
                'assigned_ip': assigned_ip,
                'mac': mac,
                'dhcp': dhcp,
                'lease_time': lease_time,
                'timestamp': timestamp.isoformat()
            })
    else:
        form = NetworkForm()
    return render(request, 'form.html', {'form': form})

def view_leases(request):
    leases = Lease.objects.all()
    return render(request, 'leases.html', {'leases': leases})