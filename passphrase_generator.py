#!/usr/bin/env python3
"""
Passphrase Generator - Generate memorable passphrases from word lists
"""

import argparse
import random
import sys


# Common word list for passphrase generation
WORD_LIST = [
    "abandon", "ability", "able", "about", "above", "absent", "absorb", "abstract",
    "academy", "accent", "accept", "access", "accident", "account", "accuse", "achieve",
    "acid", "acoustic", "acquire", "across", "act", "action", "actor", "actual",
    "acute", "adapt", "add", "addict", "address", "adjust", "admin", "admit",
    "adobe", "adopt", "adore", "adorn", "adult", "advance", "advent", "adverb",
    "advise", "advocate", "affair", "afford", "afraid", "after", "again", "against",
    "age", "agent", "agree", "ahead", "aim", "air", "airport", "aisle",
    "alarm", "album", "alcohol", "alert", "alien", "align", "alike", "alive",
    "allow", "alloy", "allure", "ally", "almanac", "almost", "alone", "along",
    "aloud", "alpha", "already", "also", "altar", "alter", "always", "amateur",
    "amaze", "ambiguous", "ambition", "ambulance", "amend", "america", "among", "amount",
    "amuse", "analyst", "anchor", "ancient", "and", "android", "angel", "anger",
    "angle", "angry", "anguish", "animal", "animate", "ankle", "annex", "announce",
    "annoy", "annual", "another", "answer", "antenna", "antique", "anxiety", "any",
    "apart", "apartment", "apology", "app", "appeal", "appear", "appease", "append",
    "appetite", "apple", "appliance", "application", "apply", "appoint", "appreciate", "approach"
]


class PassphraseGenerator:
    """Generate memorable passphrases from word lists."""

    def __init__(self, word_list=None):
        self.word_list = word_list or WORD_LIST

    def generate(self, word_count=4, separator="-", capitalize=False):
        """
        Generate a passphrase.

        Args:
            word_count (int): Number of words in the passphrase (default: 4)
            separator (str): Separator between words (default: "-")
            capitalize (bool): Capitalize first letter of each word (default: False)

        Returns:
            str: Generated passphrase
        """
        if word_count < 1:
            raise ValueError("Word count must be at least 1")

        if len(self.word_list) < word_count:
            raise ValueError(f"Not enough words in list. Need {word_count}, have {len(self.word_list)}")

        words = random.sample(self.word_list, word_count)

        if capitalize:
            words = [word.capitalize() for word in words]

        return separator.join(words)

    def generate_multiple(self, count=1, word_count=4, separator="-", capitalize=False):
        """
        Generate multiple passphrases.

        Args:
            count (int): Number of passphrases to generate
            word_count (int): Number of words per passphrase
            separator (str): Separator between words
            capitalize (bool): Capitalize first letter of each word

        Returns:
            list: List of generated passphrases
        """
        return [
            self.generate(word_count, separator, capitalize)
            for _ in range(count)
        ]


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Generate memorable passphrases',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s                          # Generate 1 passphrase (4 words)
  %(prog)s -w 5                     # Generate 1 passphrase (5 words)
  %(prog)s -n 5 -w 4               # Generate 5 passphrases (4 words each)
  %(prog)s --capitalize            # Capitalize each word
  %(prog)s -s "_"                  # Use underscore as separator
  %(prog)s -n 3 -w 6 --capitalize  # Generate 3 passphrases (6 capitalized words)
        '''
    )

    parser.add_argument(
        '-n', '--number',
        type=int,
        default=1,
        help='Number of passphrases to generate (default: 1)'
    )

    parser.add_argument(
        '-w', '--words',
        type=int,
        default=4,
        help='Number of words per passphrase (default: 4)'
    )

    parser.add_argument(
        '-s', '--separator',
        type=str,
        default='-',
        help='Separator between words (default: -)'
    )

    parser.add_argument(
        '--capitalize',
        action='store_true',
        help='Capitalize first letter of each word'
    )

    args = parser.parse_args()

    # Validate arguments
    if args.number < 1:
        print("Error: Number must be at least 1", file=sys.stderr)
        sys.exit(1)

    if args.words < 1:
        print("Error: Word count must be at least 1", file=sys.stderr)
        sys.exit(1)

    try:
        generator = PassphraseGenerator()
        passphrases = generator.generate_multiple(
            count=args.number,
            word_count=args.words,
            separator=args.separator,
            capitalize=args.capitalize
        )

        # Display results
        if args.number == 1:
            print(f"Generated Passphrase: {passphrases[0]}")
        else:
            print(f"Generated {args.number} Passphrases:")
            print("-" * 40)
            for i, passphrase in enumerate(passphrases, 1):
                print(f"{i:2d}. {passphrase}")
            print("-" * 40)

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
