# Cipher Toolkit

A Python desktop app for encrypting and decrypting text with
additive, multiplicative and affine ciphers.

## Features
- Encrypt and decrypt text with an additive (Caesar) cipher
- Multiplicative and affine ciphers
- Simple desktop interface

## Built with
- Python
- CustomTkinter

## How to run
1. Install Python 3.x
2. Install the dependency: `pip install customtkinter`
3. Run the app: `python main.py`

## What I learned
- How additive, multiplicative and affine ciphers work, including the
  modular arithmetic behind them
- Why the key matters: for multiplicative and affine ciphers the key
  must be coprime with the alphabet size, or decryption won't work
- How to build a desktop interface with CustomTkinter and connect it
  to the encryption logic
- How to organize the code so the cipher functions are separate from
  the interface

## Author
Artur Ivanchenko.
