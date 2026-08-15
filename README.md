# Auto Passwords Generator

A secure, fast, and flexible CLI tool for generating random passwords with customizable options.

## Features

✨ **Easy to Use** - Simple command-line interface  
🔐 **Secure** - Uses Python's `random` module for cryptographically independent passwords  
⚙️ **Customizable** - Control length, character types, and exclusions  
📦 **Lightweight** - No external dependencies required  
🚀 **Fast** - Generate multiple passwords instantly  

## Installation

1. Clone the repository:
```bash
git clone https://github.com/adel307/auto-passwords-generator.git
cd auto-passwords-generator
```

2. Make the script executable (optional):
```bash
chmod +x password_generator.py
```

## Usage

### Basic Usage

Generate a single 16-character password:
```bash
python3 password_generator.py
```

Output:
```
Generated Password: aB3$xY9@mN2&pQ5#
```

### Generate Multiple Passwords

Generate 5 passwords:
```bash
python3 password_generator.py -n 5
```

Output:
```
Generated 5 Passwords:
----------------------------------------
 1. kL7$wE4&tR2@hJ9#
 2. mN5#bV8$cX3@fG6!
 3. pQ2&jK9$dL4@sW7#
 4. zH8!aS3$tY6@mP1&
 5. vC5#nR9$eF2@gJ7!
----------------------------------------
```

### Customize Password Length

Generate a 24-character password:
```bash
python3 password_generator.py -l 24
```

Output:
```
Generated Password: aB3$xY9@mN2&pQ5#kL7$wE4&
```

### Exclude Character Types

Generate a password without special characters:
```bash
python3 password_generator.py --no-special
```

Generate a password without uppercase letters:
```bash
python3 password_generator.py --no-uppercase
```

Generate a password without digits:
```bash
python3 password_generator.py --no-digits
```

### Exclude Specific Characters

Exclude specific characters from the password:
```bash
python3 password_generator.py -e "!@#$%"
```

### Combined Options

Generate 10 passwords, 20 characters each, without special characters:
```bash
python3 password_generator.py -n 10 -l 20 --no-special
```

## Command-Line Options

| Option | Short | Long | Description |
|--------|-------|------|-------------|
| Number | `-n` | `--number` | Number of passwords to generate (default: 1) |
| Length | `-l` | `--length` | Length of each password (default: 16) |
| Exclude Uppercase | | `--no-uppercase` | Exclude uppercase letters |
| Exclude Digits | | `--no-digits` | Exclude digits |
| Exclude Special | | `--no-special` | Exclude special characters |
| Exclude Chars | `-e` | `--exclude` | Characters to exclude from password |
| Help | `-h` | `--help` | Show help message |

## Examples

```bash
# Generate 1 password (16 chars)
python3 password_generator.py

# Generate 1 password (20 chars)
python3 password_generator.py -l 20

# Generate 5 passwords (12 chars each)
python3 password_generator.py -n 5 -l 12

# Generate password without special chars
python3 password_generator.py --no-special

# Generate password without uppercase
python3 password_generator.py --no-uppercase

# Generate password without digits
python3 password_generator.py --no-digits

# Exclude !, @, # from password
python3 password_generator.py -e "!@#"
```

## Requirements

- Python 3.6 or higher
- No external dependencies

## How It Works

The password generator creates random passwords by:

1. Building a character set based on the options provided (lowercase, uppercase, digits, special characters)
2. Removing any excluded characters from the set
3. Randomly selecting characters from the set for the specified length
4. Returning the generated password(s)

## Security Note

This tool generates cryptographically independent random passwords suitable for most use cases. For mission-critical applications requiring cryptographic strength, consider using the `secrets` module or a dedicated cryptography library.

## License

MIT License - feel free to use and modify as needed

## Contributing

Contributions are welcome! Feel free to submit issues and pull requests to improve the project.

## Author

Created by [@adel307](https://github.com/adel307)
