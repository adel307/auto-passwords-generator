#!/usr/bin/env python3
"""
OTP Generator - Generate One-Time Passwords (OTP)
"""

import argparse
import random
import string
import sys
import time


class OTPGenerator:
    """Generate One-Time Passwords."""

    def generate(self, length=6, otp_type="numeric"):
        """
        Generate a one-time password.

        Args:
            length (int): Length of the OTP (default: 6)
            otp_type (str): Type of OTP - "numeric", "alphanumeric", or "hex" (default: "numeric")

        Returns:
            str: Generated OTP
        """
        if length < 1:
            raise ValueError("OTP length must be at least 1")

        if otp_type == "numeric":
            characters = string.digits
        elif otp_type == "alphanumeric":
            characters = string.ascii_uppercase + string.digits
        elif otp_type == "hex":
            characters = "0123456789ABCDEF"
        else:
            raise ValueError("OTP type must be 'numeric', 'alphanumeric', or 'hex'")

        otp = ''.join(random.choice(characters) for _ in range(length))
        return otp

    def generate_with_expiry(self, length=6, otp_type="numeric", expiry_seconds=300):
        """
        Generate an OTP with expiration time.

        Args:
            length (int): Length of the OTP
            otp_type (str): Type of OTP
            expiry_seconds (int): Seconds until OTP expires (default: 300/5 minutes)

        Returns:
            tuple: (otp, expiry_timestamp)
        """
        otp = self.generate(length, otp_type)
        expiry = time.time() + expiry_seconds
        return otp, expiry

    def generate_multiple(self, count=1, length=6, otp_type="numeric"):
        """
        Generate multiple OTPs.

        Args:
            count (int): Number of OTPs to generate
            length (int): Length of each OTP
            otp_type (str): Type of OTP

        Returns:
            list: List of generated OTPs
        """
        return [
            self.generate(length, otp_type)
            for _ in range(count)
        ]


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Generate One-Time Passwords (OTP)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s                          # Generate 1 numeric OTP (6 digits)
  %(prog)s -l 8                     # Generate 1 OTP (8 digits)
  %(prog)s -n 10 -l 6              # Generate 10 OTPs
  %(prog)s --type alphanumeric     # Generate alphanumeric OTP
  %(prog)s --type hex              # Generate hexadecimal OTP
  %(prog)s -n 5 --type hex         # Generate 5 hex OTPs
        '''
    )

    parser.add_argument(
        '-n', '--number',
        type=int,
        default=1,
        help='Number of OTPs to generate (default: 1)'
    )

    parser.add_argument(
        '-l', '--length',
        type=int,
        default=6,
        help='Length of each OTP (default: 6)'
    )

    parser.add_argument(
        '--type',
        type=str,
        choices=['numeric', 'alphanumeric', 'hex'],
        default='numeric',
        help='Type of OTP (default: numeric)'
    )

    args = parser.parse_args()

    # Validate arguments
    if args.length < 1:
        print("Error: OTP length must be at least 1", file=sys.stderr)
        sys.exit(1)

    if args.number < 1:
        print("Error: Number of OTPs must be at least 1", file=sys.stderr)
        sys.exit(1)

    try:
        generator = OTPGenerator()
        otps = generator.generate_multiple(
            count=args.number,
            length=args.length,
            otp_type=args.type
        )

        # Display results
        if args.number == 1:
            print(f"Generated OTP: {otps[0]}")
        else:
            print(f"Generated {args.number} OTPs ({args.type}):")
            print("-" * 40)
            for i, otp in enumerate(otps, 1):
                print(f"{i:2d}. {otp}")
            print("-" * 40)

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
