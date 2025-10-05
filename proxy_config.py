"""
Proxy configuration for automation script.
Add your proxy servers here for IP rotation.
"""

# Free proxy services (these may not work reliably)
FREE_PROXIES = [
    # Add free proxy servers here
    # {"type": "http", "host": "proxy1.example.com", "port": "8080"},
    # {"type": "http", "host": "proxy2.example.com", "port": "8080"},
]

# Paid proxy services (more reliable)
PAID_PROXIES = [
    # Add your paid proxy servers here
    # {"type": "http", "host": "premium-proxy1.com", "port": "8080", "username": "user", "password": "pass"},
    # {"type": "socks5", "host": "premium-proxy2.com", "port": "1080", "username": "user", "password": "pass"},
]

# VPN-like services (if you have access)
VPN_PROXIES = [
    # Add VPN proxy servers here
    # {"type": "http", "host": "vpn1.example.com", "port": "8080"},
]

# All available proxies
ALL_PROXIES = FREE_PROXIES + PAID_PROXIES + VPN_PROXIES + [None]  # None = no proxy

# Proxy rotation strategies
def get_random_proxy():
    """Get a random proxy from the list"""
    import random
    return random.choice(ALL_PROXIES)

def get_round_robin_proxy(index):
    """Get proxy in round-robin fashion"""
    return ALL_PROXIES[index % len(ALL_PROXIES)]

def get_no_proxy():
    """Get no proxy (direct connection)"""
    return None

# Example usage in your main script:
"""
from proxy_config import get_random_proxy, get_round_robin_proxy

# For random proxy selection:
proxy = get_random_proxy()
driver = setup_driver(proxy=proxy)

# For round-robin proxy selection:
for i, row in enumerate(data):
    proxy = get_round_robin_proxy(i)
    driver = setup_driver(proxy=proxy)
    # ... process row
"""
