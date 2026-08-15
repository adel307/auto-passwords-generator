#!/usr/bin/env python3
"""
PIN Generator - Generate random PIN codes
"""

import argparse
import random
import sys


class PINGenerator:
    """Generate random PIN codes."""

    def generate(self, length=4, include_letters=False):
        """
        Generate a random PIN.

        Args:
            length (int): Length of the PIN (default: 4)
            include_letters (bool): Include letters in PIN (default: False)

        Returns:
            str: Generated PIN
        """
        if length < 1:
            raise ValueError("PIN length must be at least 1")

        if include_letters:
            characters = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        else:
            characters = "0123456789"

        pin = ''.join(random.choice(characters) for _ in range(length))
        return pin

    def generate_multiple(self, count=1, length=4, include_letters=False):
        """
        Generate multiple PINs.

        Args:
            count (int): Number of PINs to generate
            length (int): Length of each PIN
            include_letters (bool): Include letters in PINs

        Returns:
            list: List of generated PINs
        """
        return [
            self.generate(length, include_letters)
            for _ in range(count)
        ]


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Generate random PIN codes',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s                          # Generate 1 PIN (4 digits)
  %(prog)s -l 6                     # Generate 1 PIN (6 digits)
  %(prog)s -n 10 -l 4              # Generate 10 PINs (4 digits each)
  %(prog)s --letters               # Include letters in PIN
  %(prog)s -n 5 -l 8 --letters     # Generate 5 alphanumeric PINs
        '''
    )

    parser.add_argument(
        '-n', '--number',
        type=int,
        default=1,
        help='Number of PINs to generate (default: 1)'
    )

    parser.add_argument(
        '-l', '--length',
        type=int,
        default=4,
        help='Length of each PIN (default: 4)'
    )

    parser.add_argument(
        '--letters',
        action='store_true',
        help='Include letters (A-Z) in PIN'
    )

    args = parser.parse_args()

    # Validate arguments
    if args.length < 1:
        print("Error: PIN length must be at least 1", file=sys.stderr)
        sys.exit(1)

    if args.number < 1:
        print("Error: Number of PINs must be at least 1", file=sys.stderr)
        sys.exit(1)

    try:
        generator = PINGenerator()
        pins = generator.generate_multiple(
            count=args.number,
            length=args.length,
            include_letters=args.letters
        )

        # Display results
        if args.number == 1:
            print(f"Generated PIN: {pins[0]}")
        else:
            print(f"Generated {args.number} PINs:")
            print("-" * 40)
            for i, pin in enumerate(pins, 1):
                print(f"{i:2d}. {pin}")
            print("-" * 40)

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
