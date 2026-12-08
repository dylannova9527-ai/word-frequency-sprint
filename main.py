import re
from collections import defaultdict
from pathlib import Path

def main():
    input_dir = Path('/input')
    output_dir = Path('/output')
    output_dir.mkdir(exist_ok=True)

    for input_file in input_dir.glob('*.in'):
        stem = input_file.stem
        output_file = output_dir / f"{stem}.out"

        word_counts = defaultdict(int)
        with open(input_file, 'rb') as f:
            content = f.read()
            text = content.decode('ascii', errors='replace')
            words = re.findall(r'[a-zA-Z]+', text)
            for word in words:
                word_lower = word.lower()
                word_counts[word_lower] += 1

        sorted_words = sorted(word_counts.items(), key=lambda x: (-x[1], x[0]))

        with open(output_file, 'w') as f:
            for word, count in sorted_words[:100]:
                f.write(f"{word} {count}\n")

if __name__ == '__main__':
    main()