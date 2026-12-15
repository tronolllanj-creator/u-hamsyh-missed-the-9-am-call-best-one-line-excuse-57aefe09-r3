import os
import sys


def main() -> None:
    """Write the one-line excuse to the output directory."""
    LINE = "Toast popped, butter missed, phone slipped, joined at 9:07 with jam on the camera"
    
    # Validate
    content = LINE + "\n"
    if not (1 <= len(content) <= 120 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Content validation failed")
    
    # Get output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    
    # Write
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("9 am excuse shipped:", len(LINE), "chars")


if __name__ == "__main__":
    main()
