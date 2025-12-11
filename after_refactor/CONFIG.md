# Configuration Guide

## Overview

The payment system uses a centralized configuration module (`pay/config.py`) to manage application settings. Configuration is loaded from environment variables using the `.env` file.

## Configuration Options

### Required Settings

- **API_KEY**: The API key for the payment processor (required)

### Optional Settings

- **TEST_MODE**: Enable test mode (default: `false`)
  - Set to `true` to enable test mode features
  
- **DEBUG**: Enable debug mode (default: `false`)
  - Set to `true` to enable verbose logging and debug information

## Usage

### Loading Configuration

The simplest way to use configuration is through the `get_config()` helper function:

```python
from pay.config import get_config

config = get_config()
print(f"API Key: {config.api_key}")
print(f"Test Mode: {config.test_mode}")
print(f"Debug: {config.debug}")
```

### Creating Configuration Programmatically

You can also create configuration objects directly:

```python
from pay.config import Config

# From environment
config = Config.from_env()

# From dictionary
config = Config.from_dict({
    "api_key": "your-key-here",
    "test_mode": True,
    "debug": False
})

# Direct initialization
config = Config(api_key="your-key-here", test_mode=True, debug=False)
```

## Setup

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your API key:
   ```
   API_KEY=your-actual-api-key
   ```

3. Optionally configure test mode and debug settings:
   ```
   TEST_MODE=true
   DEBUG=true
   ```

## Testing

The configuration module includes comprehensive unit tests in `pay/tests/test_config.py`. Run tests with:

```bash
python -m pytest pay/tests/test_config.py -v
```

## Error Handling

The configuration module validates settings on initialization:

- **ValueError**: Raised if API_KEY is missing or empty
- All boolean settings accept case-insensitive values (`true`, `TRUE`, `false`, `FALSE`)
