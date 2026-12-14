import os

def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    
    line = "BTC $48,250 next Friday: rallies keep failing under $50,000, so sellers fade strength while $46,000 support limits the drop."
    
    assert len(line) <= 160, f"Line exceeds 160 chars: {len(line)}"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(line)

if __name__ == "__main__":
    main()