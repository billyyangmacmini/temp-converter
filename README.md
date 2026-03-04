# Temperature Converter

A simple CLI tool to convert temperatures between Celsius and Fahrenheit.

## Usage

```bash
# Convert Celsius to Fahrenheit
python temp_converter.py 25 --to-fahrenheit

# Convert Fahrenheit to Celsius  
python temp_converter.py 77 --to-celsius

# Show both conversions
python temp_converter.py 25
```

## Testing

```bash
python -m unittest test_temp_converter.py
```

## Installation

```bash
chmod +x temp_converter.py
./temp_converter.py --help
```