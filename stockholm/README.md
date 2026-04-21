## Description

Stockholm is a Python-based program that simulates ransomware behavior for educational purposes. It demonstrates how file encryption malware works while providing safe controls and reversal capabilities.

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd stockholm
pip install cryptography
make setup
# Encrypt files in ~/infection
python stockholm.py "your-16-character-key"

# Decrypt files
python stockholm.py -r "your-16-character-key"

# Silent mode (no output)
python stockholm.py -s "your-16-character-key"

# Silent mode decryption (no output)
python stockholm.py -s -r "your-16-character-key"

# Show version
python stockholm.py -v

# Show help
python stockholm.py -h