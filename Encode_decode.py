import random

def encode(number):
    """
    Splits a number into high and low bytes.
    Example: 2850 -> high=11, low=34
    """
    high = number // 256
    low = number % 256
    return high, low

def decode(high, low):
    """
    Rebuilds the original value from high and low bytes.
    """
    return (high * 256) + low

def run_tests():
    """
    Loop 10 times:
    - Generate random number
    - Encode
    - Decode
    - Check if decoded == original
    - Print result
    """
    print("Starting 10 random tests...\n")
    for i in range(1, 11):
        # Generate random number (using 0 to 65535 for standard 16-bit range)
        original = random.randint(0, 65535)
        
        # Encode
        high, low = encode(original)
        
        # Decode
        decoded = decode(high, low)
        
        # Check if decoded == original
        success = (original == decoded)
        
        # Print result
        print(f"Test {i}: Original: {original}")
        print(f"  Encoded -> High: {high}, Low: {low}")
        print(f"  Decoded -> {decoded}")
        if success:
            print("  Result  -> PERFECT MATCH\n")
        else:
            print("  Result  -> FAILED MATCH\n")

if __name__ == "__main__":
    run_tests()
    print("Part 1 is DONE.")
