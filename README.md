# Automated Signup Bot

A Python automation script that uses Selenium WebDriver to automate signup processes for web services. The script reads user data from a CSV file and automatically fills out signup forms.

## Features

- ✅ **Automated Form Filling**: Automatically fills email and phone fields
- ✅ **Iframe Support**: Handles forms embedded in iframes
- ✅ **CSV Integration**: Reads user data from CSV files
- ✅ **Progress Tracking**: Marks completed signups in CSV
- ✅ **Error Handling**: Robust error handling and logging
- ✅ **Resume Capability**: Can restart and continue from where it left off
- ✅ **Proxy Support**: Optional proxy rotation for different IP addresses
- ✅ **Real-time Logging**: Detailed logging to console and file

## Requirements

- Python 3.12+
- Chrome browser
- ChromeDriver (automatically managed by webdriver-manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd automate_login
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Ensure Chrome browser is installed on your system.

## Usage

### Basic Usage

1. Prepare your CSV file with the following format:
```csv
email,phone,url
user1@example.com,1234567890,https://example.com/signup
user2@example.com,0987654321,https://example.com/signup
```

2. Run the automation script:
```bash
python3 automate_login_clean.py
```

### With Proxy Support

1. Configure proxies in `proxy_config.py`:
```python
PAID_PROXIES = [
    {"type": "http", "host": "proxy1.example.com", "port": "8080"},
    {"type": "http", "host": "proxy2.example.com", "port": "8080"},
]
```

2. Run with proxy support:
```bash
python3 automate_login_with_proxies.py
```

## CSV Format

The script expects a CSV file with the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| email | User's email address | user@example.com |
| phone | User's phone number | 1234567890 |
| url | Signup URL | https://example.com/signup |
| status | Processing status (auto-added) | complete/failed/pending |

## File Structure

```
automate_login/
├── automate_login_clean.py      # Main automation script
├── automate_login_with_proxies.py # Script with proxy support
├── proxy_config.py              # Proxy configuration
├── proxy_example.py            # Proxy usage examples
├── test_ip_rotation.py         # IP rotation testing
├── requirements.txt            # Python dependencies
├── logins.csv                  # User data (your file)
├── automation.log             # Execution logs
└── README.md                  # This file
```

## Configuration

### Chrome Options

The script uses the following Chrome options for optimal automation:
- Anti-detection measures
- Disabled automation indicators
- Custom user agent
- No sandbox mode

### Proxy Configuration

Supported proxy types:
- HTTP proxies
- SOCKS5 proxies
- Authenticated proxies

Example proxy configuration:
```python
proxies = [
    {"type": "http", "host": "proxy1.com", "port": "8080"},
    {"type": "socks5", "host": "proxy2.com", "port": "1080"},
    None  # No proxy option
]
```

## Logging

The script provides detailed logging:
- Console output for real-time monitoring
- Log file (`automation.log`) for detailed records
- Success/failure tracking
- Error reporting

## Error Handling

The script includes robust error handling:
- **Timeout Protection**: Prevents infinite waits
- **Element Detection**: Multiple fallback selectors
- **Iframe Handling**: Automatic iframe detection and switching
- **Consecutive Failure Protection**: Stops after 3 consecutive failures
- **Resume Capability**: Can restart from where it left off

## Legal Considerations

⚠️ **Important**: Always ensure your automation complies with:
- Website terms of service
- Local laws and regulations
- Data protection requirements
- Rate limiting policies

## Troubleshooting

### Common Issues

1. **Chrome not found**: Ensure Chrome is installed and accessible
2. **Element not found**: Check if the website structure has changed
3. **Proxy connection failed**: Verify proxy server status and credentials
4. **CSV format errors**: Ensure CSV has correct column format

### Debug Mode

For debugging, you can:
1. Check the `automation.log` file for detailed logs
2. Run with verbose output: `python3 -u automate_login_clean.py`
3. Use the test scripts to verify functionality

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational and testing purposes. Please use responsibly and in accordance with applicable laws and website terms of service.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the logs for error details
3. Ensure all dependencies are installed
4. Verify your CSV format is correct

## Changelog

### v1.0.0
- Initial release
- Basic automation functionality
- CSV integration
- Iframe support
- Proxy support
- Error handling and logging