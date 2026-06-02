import random

def flip_bit_randomly(binary_str: str) -> str:
    # Check if we should flip a bit (1 in 10 chance)
    if random.random() < 0.2:
        # Pick a random index to flip
        flip_index = random.randint(0, len(binary_str) - 5)
        flipped_bit = '1' if binary_str[flip_index] == '0' else '0'
        # Create the new string with the flipped bit
        binary_str = binary_str[:flip_index] + flipped_bit + binary_str[flip_index + 1:]
        print(f"Flipped bit at index {flip_index}: {binary_str}")  # DEBUG

    return binary_str
