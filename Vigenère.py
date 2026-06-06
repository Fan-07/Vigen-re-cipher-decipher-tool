def encode(text, key):
    key = key.upper()
    result = []
    i = 0
    for c in text:
        if c.isalpha():
            base = 65 if c.isupper() else 97
            shift = ord(key[i % len(key)]) - 65
            result.append(chr((ord(c) - base + shift) % 26 + base))
            i += 1
        else:
            result.append(c)
    return ''.join(result)


def decode(text, key):
    key = key.upper()
    result = []
    i = 0
    for c in text:
        if c.isalpha():
            base = 65 if c.isupper() else 97
            shift = ord(key[i % len(key)]) - 65
            result.append(chr((ord(c) - base - shift) % 26 + base))
            i += 1
        else:
            result.append(c)
    return ''.join(result)


def get_key():
    while True:
        key = input("Enter keyword (letters only): ").strip()
        if key.isalpha():
            return key
        print("  Key must contain letters only. Try again.")


def main():
    print("=" * 40)
    print("       Vigenère Cipher Tool")
    print("  Uses a repeating keyword as shift")
    print("=" * 40)
    print()

    mode = input("  [E]ncode or [D]ecode? ").strip().upper()
    if mode not in ('E', 'D'):
        print("  Invalid choice. Enter E or D.")
        return

    print()
    text = input("Enter text: ").strip()
    key  = get_key()

    print()
    if mode == 'E':
        output = encode(text, key)
        print(f"  Input  : {text}")
        print(f"  Key    : {key}")
        print(f"  Encoded: {output}")
    else:
        output = decode(text, key)
        print(f"  Input  : {text}")
        print(f"  Key    : {key}")
        print(f"  Decoded: {output}")

    print()


if __name__ == "__main__":
    main()
