#!/usr/bin/env python3
"""
Auto Password Generator - A CLI tool for generating secure random passwords
"""

import argparse
import random
import string
import sys


class PasswordGenerator:
    """Generate secure random passwords with customizable options."""

    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.special_chars = string.punctuation

    def generate(self, length=16, use_uppercase=True, use_digits=True, 
                 use_special=True, exclude_chars=""):
        """
        Generate a random password.

        Args:
            length (int): Length of the password (default: 16)
            use_uppercase (bool): Include uppercase letters (default: True)
            use_digits (bool): Include digits (default: True)
            use_special (bool): Include special characters (default: True)
            exclude_chars (str): Characters to exclude from password (default: "")

        Returns:
            str: Generated password
        """
        if length < 1:
            raise ValueError("Password length must be at least 1")

        # Build character set
        char_set = self.lowercase

        if use_uppercase:
            char_set += self.uppercase
        if use_digits:
            char_set += self.digits
        if use_special:
            char_set += self.special_chars

        # Remove excluded characters
        char_set = ''.join(c for c in char_set if c not in exclude_chars)

        if not char_set:
            raise ValueError("No characters available for password generation")

        # Generate password
        password = ''.join(random.choice(char_set) for _ in range(length))
        return password

    def generate_multiple(self, count=1, length=16, use_uppercase=True,
                         use_digits=True, use_special=True, exclude_chars=""):
        """
        Generate multiple random passwords.

        Args:
            count (int): Number of passwords to generate
            length (int): Length of each password
            use_uppercase (bool): Include uppercase letters
            use_digits (bool): Include digits
            use_special (bool): Include special characters
            exclude_chars (str): Characters to exclude

        Returns:
            list: List of generated passwords
        """
        return [
            self.generate(length, use_uppercase, use_digits, use_special, exclude_chars)
            for _ in range(count)
        ]


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Generate secure random passwords',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s                          # Generate 1 password (16 chars)
  %(prog)s -l 20                    # Generate 1 password (20 chars)
  %(prog)s -n 5 -l 12              # Generate 5 passwords (12 chars each)
  %(prog)s --no-special            # Generate password without special chars
  %(prog)s --no-uppercase          # Generate password without uppercase
  %(prog)s --no-digits             # Generate password without digits
  %(prog)s -e "!@#"                # Exclude !, @, # from password
        '''
    )

    parser.add_argument(
        '-n', '--number',
        type=int,
        default=1,
        help='Number of passwords to generate (default: 1)'
    )

    parser.add_argument(
        '-l', '--length',
        type=int,
        default=16,
        help='Length of each password (default: 16)'
    )

    parser.add_argument(
        '--no-uppercase',
        action='store_true',
        help='Exclude uppercase letters'
    )

    parser.add_argument(
        '--no-digits',
        action='store_true',
        help='Exclude digits'
    )

    parser.add_argument(
        '--no-special',
        action='store_true',
        help='Exclude special characters'
    )

    parser.add_argument(
        '-e', '--exclude',
        type=str,
        default='',
        help='Characters to exclude from password'
    )

    args = parser.parse_args()

    # Validate arguments
    if args.length < 1:
        print("Error: Password length must be at least 1", file=sys.stderr)
        sys.exit(1)

    if args.number < 1:
        print("Error: Number of passwords must be at least 1", file=sys.stderr)
        sys.exit(1)

    if args.no_uppercase and args.no_digits and args.no_special:
        print("Error: At least one character type must be enabled", file=sys.stderr)
        sys.exit(1)

    try:
        generator = PasswordGenerator()
        passwords = generator.generate_multiple(
            count=args.number,
            length=args.length,
            use_uppercase=not args.no_uppercase,
            use_digits=not args.no_digits,
            use_special=not args.no_special,
            exclude_chars=args.exclude
        )

        # Display results
        if args.number == 1:
            print(f"Generated Password: {passwords[0]}")
        else:
            print(f"Generated {args.number} Passwords:")
            print("-" * 40)
            for i, password in enumerate(passwords, 1):
                print(f"{i:2d}. {password}")
            print("-" * 40)

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
