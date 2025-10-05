# Proxy Support for Automation Script

This guide explains how to use different IP addresses with the automation script to avoid rate limiting and test from different geographic locations.

## Overview

The automation script now supports proxy rotation, allowing you to:
- Use different IP addresses for each request
- Avoid rate limiting from the target website
- Test from different geographic locations
- Distribute requests across multiple proxy servers

## Files

- `automate_login_with_proxies.py` - Enhanced version with proxy support
- `proxy_config.py` - Configuration file for proxy servers
- `proxy_example.py` - Examples of how to use proxies
- `test_ip_rotation.py` - Simple script to test IP rotation

## Quick Start

### 1. Basic Usage (No Proxy)

```bash
python3 automate_login_with_proxies.py
```

This will run with direct connections (no proxy).

### 2. With Proxy Configuration

Edit `proxy_config.py` to add your proxy servers:

```python
PAID_PROXIES = [
    {"type": "http", "host": "your-proxy1.com", "port": "8080"},
    {"type": "http", "host": "your-proxy2.com", "port": "8080"},
    {"type": "socks5", "host": "your-proxy3.com", "port": "1080"},
]
```

### 3. Test IP Rotation

```bash
python3 test_ip_rotation.py
```

This will test your proxy configuration and show the IP addresses being used.

## Proxy Types Supported

### HTTP Proxies
```python
{"type": "http", "host": "proxy.example.com", "port": "8080"}
```

### SOCKS5 Proxies
```python
{"type": "socks5", "host": "proxy.example.com", "port": "1080"}
```

### Authenticated Proxies
```python
{
    "type": "http", 
    "host": "proxy.example.com", 
    "port": "8080",
    "username": "your_username",
    "password": "your_password"
}
```

## Proxy Sources

### Free Proxy Services
- **FreeProxyList**: https://www.freeproxylist.net/
- **ProxyList**: https://www.proxy-list.download/
- **HideMyName**: https://hidemy.name/en/proxy-list/

⚠️ **Warning**: Free proxies are often unreliable and may be slow or blocked.

### Paid Proxy Services (Recommended)
- **Bright Data**: https://brightdata.com/
- **Oxylabs**: https://oxylabs.io/
- **Smartproxy**: https://smartproxy.com/
- **ProxyMesh**: https://proxymesh.com/

### VPN Services
- **NordVPN**: https://nordvpn.com/
- **ExpressVPN**: https://expressvpn.com/
- **Surfshark**: https://surfshark.com/

## Configuration Examples

### Example 1: Basic Proxy List

```python
# In proxy_config.py
PAID_PROXIES = [
    {"type": "http", "host": "proxy1.example.com", "port": "8080"},
    {"type": "http", "host": "proxy2.example.com", "port": "8080"},
    {"type": "http", "host": "proxy3.example.com", "port": "8080"},
]
```

### Example 2: Mixed Proxy Types

```python
PAID_PROXIES = [
    {"type": "http", "host": "http-proxy.example.com", "port": "8080"},
    {"type": "socks5", "host": "socks-proxy.example.com", "port": "1080"},
    {"type": "http", "host": "another-proxy.example.com", "port": "3128"},
]
```

### Example 3: Geographic Distribution

```python
# Proxies from different countries
GEO_PROXIES = [
    {"type": "http", "host": "us-proxy.example.com", "port": "8080", "country": "US"},
    {"type": "http", "host": "uk-proxy.example.com", "port": "8080", "country": "UK"},
    {"type": "http", "host": "ca-proxy.example.com", "port": "8080", "country": "CA"},
]
```

## Usage Patterns

### Random Proxy Selection
```python
from proxy_config import get_random_proxy

proxy = get_random_proxy()
driver = setup_driver(proxy=proxy)
```

### Round-Robin Proxy Selection
```python
from proxy_config import get_round_robin_proxy

for i, row in enumerate(data):
    proxy = get_round_robin_proxy(i)
    driver = setup_driver(proxy=proxy)
    # Process row
```

### Geographic Rotation
```python
# Use different proxies for different regions
geo_proxies = {
    "US": [{"type": "http", "host": "us1.example.com", "port": "8080"}],
    "EU": [{"type": "http", "host": "eu1.example.com", "port": "8080"}],
    "AS": [{"type": "http", "host": "as1.example.com", "port": "8080"}],
}
```

## Best Practices

### 1. Proxy Rotation
- Rotate proxies for each request
- Use different proxy types (HTTP, SOCKS5)
- Distribute requests across multiple proxy servers

### 2. Rate Limiting
- Add delays between requests
- Monitor for rate limiting responses
- Switch proxies when rate limited

### 3. Error Handling
- Test proxies before using them
- Have fallback options (direct connection)
- Log proxy performance

### 4. Security
- Use authenticated proxies when possible
- Avoid logging sensitive proxy credentials
- Rotate credentials regularly

## Troubleshooting

### Common Issues

1. **Proxy Connection Failed**
   - Check proxy server status
   - Verify credentials
   - Try different proxy types

2. **Slow Performance**
   - Use faster proxy servers
   - Reduce concurrent requests
   - Optimize proxy selection

3. **IP Still Detected**
   - Check for IP leaks
   - Use VPN + proxy combination
   - Verify proxy configuration

### Debug Commands

```bash
# Test proxy connectivity
python3 test_ip_rotation.py

# Check current IP
curl https://httpbin.org/ip

# Test specific proxy
curl --proxy http://proxy.example.com:8080 https://httpbin.org/ip
```

## Legal Considerations

⚠️ **Important**: Always ensure your proxy usage complies with:
- Website terms of service
- Local laws and regulations
- Data protection requirements
- Rate limiting policies

## Support

For issues with proxy configuration:
1. Check proxy server status
2. Verify network connectivity
3. Test with simple scripts first
4. Review proxy provider documentation

## Example Output

```
Starting automation process with proxy support
Found 100 rows in CSV

--- Processing Row 1 ---
Email: test1@example.com
Phone: 1234567890
URL: https://withspec.com?ref_id=V1MTCUC3C
Using proxy: proxy1.example.com:8080
Current IP: 192.168.1.100
✓ Signup completed successfully
✓ Row 1 marked as complete

--- Processing Row 2 ---
Email: test2@example.com
Phone: 1234567891
URL: https://withspec.com?ref_id=V1MTCUC3C
Using proxy: proxy2.example.com:8080
Current IP: 192.168.1.101
✓ Signup completed successfully
✓ Row 2 marked as complete
```
