import re
from typing import List, Dict, Tuple


def parse_csv(text: str) -> List[List[str]]:
    lines = text.strip().split('\n')
    result = []
    for line in lines:
        if ',' in line:
            result.append([cell.strip() for cell in line.split(',')])
        elif '|' in line:
            result.append([cell.strip() for cell in line.split('|')])
        elif '\t' in line:
            result.append([cell.strip() for cell in line.split('\t')])
        else:
            result.append([line.strip()])
    return result


def parse_key_value(text: str) -> Dict[str, float]:
    result = {}
    pattern = r'(\w+):\s*([\d.]+)'
    matches = re.findall(pattern, text)
    for label, value in matches:
        result[label] = float(value)
    return result


def to_markdown_table(data: List[List[str]]) -> str:
    if not data:
        return "No data to format"

    col_widths = [max(len(row[i]) for row in data) if i < len(data[0]) else 0 
                  for i in range(len(data[0]))]

    lines = []
    for i, row in enumerate(data):
        cells = [cell.ljust(col_widths[j]) for j, cell in enumerate(row)]
        lines.append("| " + " | ".join(cells) + " |")
        
        if i == 0:
            lines.append("|" + "|".join(["-" * (w + 2) for w in col_widths]) + "|")

    return "\n".join(lines)


def to_ascii_table(data: List[List[str]]) -> str:
    if not data:
        return "No data to format"

    col_widths = [max(len(row[i]) for row in data) if i < len(data[0]) else 0 
                  for i in range(len(data[0]))]
    border = "+" + "+".join(["-" * (w + 2) for w in col_widths]) + "+"

    lines = [border]
    for row in data:
        cells = [cell.ljust(col_widths[j]) for j, cell in enumerate(row)]
        lines.append("| " + " | ".join(cells) + " |")
        lines.append(border)

    return "\n".join(lines)


def get_text_stats(text: str) -> Dict[str, int]:
    words = text.split()
    return {
        "characters": len(text),
        "characters (no spaces)": len(text.replace(" ", "")),
        "words": len(words),
        "lines": len(text.strip().split('\n')),
        "paragraphs": len([p for p in text.split('\n\n') if p.strip()])
    }


def word_frequency(text: str, top_n: int = 10) -> List[Tuple[str, int]]:
    words = re.findall(r'\b\w+\b', text.lower())
    freq = {}
    for word in words:
        if len(word) > 2:
            freq[word] = freq.get(word, 0) + 1
    return sorted(freq.items(), key=lambda x: x[1], reverse=True)[:top_n]
