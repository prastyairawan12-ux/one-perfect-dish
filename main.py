#!/usr/bin/env python3
"""Writes the picked entry text to /output/entry.txt (mode 0644)."""
import hashlib
import os

ENTRY = 'Nasi Goreng Kampung (serves 2)\nIngredients: 2 cups cold cooked rice, 2 eggs, 3 cloves garlic, 2 shallots, 2 red chillies, 2 tbsp sweet soy sauce (kecap manis), 1 tbsp soy sauce, 1 tsp shrimp paste (terasi), 2 spring onions, 3 tbsp oil, salt.\n1. Pound garlic, shallots, chillies and terasi into a paste.\n2. Fry the paste in hot oil for 1 minute until fragrant.\n3. Push aside, scramble the eggs, then mix in.\n4. Add rice, kecap manis and soy sauce; toss on high heat 3 minutes until smoky.\n5. Taste, add salt, top with spring onions. Serve with fried egg and cucumber. The wok smoke, sweet kecap and chilli heat make it taste like a Jakarta street stall at midnight.'
EXPECTED_LEN = 664
EXPECTED_SHA256 = "6516a0d75082d40b1a8569da76e4f81aa6c969401e034df2c179ce0bca269b21"

def main():
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert len(ENTRY) == EXPECTED_LEN, f"char count {len(ENTRY)} != {EXPECTED_LEN}"
    assert len(data) == EXPECTED_LEN, "byte length differs from char length (non-ASCII?)"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "sha mismatch before write"
    assert "\r" not in ENTRY, "carriage return not allowed"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert not ENTRY.startswith("\n") and not ENTRY.endswith("\n"), "no leading/trailing newline allowed"
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        back = f.read()
    assert back == data, "round-trip mismatch"
    assert hashlib.sha256(back).hexdigest() == EXPECTED_SHA256, "sha mismatch after write"
    assert os.path.getsize("/output/entry.txt") == len(data), "on-disk size differs from expected"
    mode = oct(os.stat("/output/entry.txt").st_mode & 0o777)
    assert mode == "0o644", f"mode {mode} != 0o644"
    # Re-stat after the verify-read: mode must still be 0644 once the file is closed.
    mode2 = oct(os.stat("/output/entry.txt").st_mode & 0o777)
    assert mode2 == "0o644", f"mode changed after read: {mode2}"
    print(f"wrote /output/entry.txt: {len(data)} bytes sha256={EXPECTED_SHA256} mode={mode}")

if __name__ == "__main__":
    main()
