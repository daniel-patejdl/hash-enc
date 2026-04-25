# hash-enc
![License: MIT](https://shields.io)

A small Python library for generating cryptographic hashes and Base64-encoded output from binary data, bundled with a desktop GUI for quick file inspection.

## Features

- **Hashes:** CRC32, MD5, SHA1, SHA256, SHA512, SHA3-256, SHA3-512
- **Encoding:** Base64 encode/decode
- **GUI:** drag-and-drop file inspection with one-click copy

## Library usage

```python
from src.hash import Hash, HashType
from src.base64encoder import Base64Codec

data = b"hello world"

sha256 = Hash.get(HashType.SHA256, data)   # returns hex string
encoded = Base64Codec.encode(data)         # returns bytes
decoded = Base64Codec.decode(encoded)      # returns bytes
```

## GUI

Drop any file onto the window to instantly display all hashes and the Base64 representation of its contents. Individual fields can be copied via right-click or Ctrl+C; the full Base64 output has a dedicated copy button.

## Installation

```bash
pip install -r requirements.txt
```

## Running

```bash
# Run directly
python src/main.py

# Or build a standalone executable
pyinstaller main.spec
dist/main.exe
```

## License
This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.
