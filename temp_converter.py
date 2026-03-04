#!/usr/bin/env python3
"""
Temperature Converter CLI Tool
A simple command-line tool to convert temperatures between Celsius and Fahrenheit.
"""

import argparse
import sys


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9


def main():
    parser = argparse.ArgumentParser(
        description="Convert temperatures between Celsius and Fahrenheit"
    )
    parser.add_argument(
        "temperature",
        type=float,
        help="Temperature value to convert"
    )
    parser.add_argument(
        "--to-fahrenheit", "-f",
        action="store_true",
        help="Convert from Celsius to Fahrenheit"
    )
    parser.add_argument(
        "--to-celsius", "-c",
        action="store_true",
        help="Convert from Fahrenheit to Celsius"
    )
    
    args = parser.parse_args()
    
    if args.to_fahrenheit:
        result = celsius_to_fahrenheit(args.temperature)
        print(f"{args.temperature}°C = {result:.2f}°F")
    elif args.to_celsius:
        result = fahrenheit_to_celsius(args.temperature)
        print(f"{args.temperature}°F = {result:.2f}°C")
    else:
        # Default: show both conversions
        print(f"Temperature: {args.temperature}")
        print(f"  {celsius_to_fahrenheit(args.temperature):.2f}°F (if Celsius)")
        print(f"  {fahrenheit_to_celsius(args.temperature):.2f}°C (if Fahrenheit)")


if __name__ == "__main__":
    main()