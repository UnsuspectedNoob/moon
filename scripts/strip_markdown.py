#!/usr/bin/env python3
r"""
strip_markdown.py - Complete Markdown to Clean Plain Text Converter

This script thoroughly parses and converts Markdown files (such as academic
dissertations, technical documentation, and language specifications like MOON-v3.md)
into clean, pristine, 100% markdown-syntax-free .txt files.

Supported transformations:
1. Headers (#, ##, ###, ####, etc.) -> Clean capitalized/plain section titles.
2. Code Blocks (```lang ... ```) -> Code fence markers stripped; code indentation,
   ASCII architecture diagrams, and box tables cleanly preserved.
3. Typography & Styling:
   - Bold/Italics (***text***, **text**, *text*, ___text___, __text__, _text_) -> text
   - Multi-backtick inline spans (``` ` ```, `` ` ``) -> `
   - Inline code (`code`) -> code
   - Strikethrough (~~text~~) -> text
4. Links & Images:
   - Markdown links ([text](url)) -> text
   - Images (![alt](url)) -> [alt]
5. LaTeX Math Expressions:
   - Inline math ($O(K)$, $p < lbp$) -> O(K), p < lbp
   - Block math ($$...$$) -> Cleanly formatted plain text equations
6. Blockquotes & Callouts:
   - > [!NOTE], > [!TIP], > [!IMPORTANT] -> NOTE: ..., TIP: ..., IMPORTANT: ...
   - > quote text -> quote text
7. Escaped Characters & Line Breaks:
   - Markdown hard-break trailing backslashes (\) -> Clean newlines
   - Escaped punctuation (\*, \_, \$, \[, \], etc.) -> Unescaped characters
   - Horizontal rules (---, ***, ___) -> Clean 72-character divider lines
"""

import sys
import os
import re

def clean_latex_math(text):
    """Converts LaTeX mathematical expressions into clean plain text."""
    replacements = [
        (r'\\text\{([^}]+)\}', r'\1'),
        (r'\\texttt\{([^}]+)\}', r'\1'),
        (r'\\mathbf\{([^}]+)\}', r'\1'),
        (r'\\mathit\{([^}]+)\}', r'\1'),
        (r'\\mathrm\{([^}]+)\}', r'\1'),
        (r'\\operatorname\{([^}]+)\}', r'\1'),
        (r'\\times', r'*'),
        (r'\\le\b|\\leq\b', r'<='),
        (r'\\ge\b|\\geq\b', r'>='),
        (r'\\neq\b|\\ne\b', r'!='),
        (r'\\leftarrow|\\gets', r'<-'),
        (r'\\rightarrow|\\to', r'->'),
        (r'\\sum', r'SUM'),
        (r'\\prod', r'PROD'),
        (r'\\dots|\\cdots|\\ldots', r'...'),
        (r'\\quad', r'    '),
        (r'\\qquad', r'        '),
        (r'\\begin\{cases\}', r''),
        (r'\\end\{cases\}', r''),
        (r'\\begin\{array\}\{[^}]*\}', r''),
        (r'\\end\{array\}', r''),
        (r'\\arg\\max', r'argmax'),
        (r'\\alpha', r'alpha'),
        (r'\\beta', r'beta'),
        (r'\\gamma', r'gamma'),
        (r'\\Delta', r'Delta'),
        (r'\\pm', r'+/-'),
        (r'\\approx', r'~='),
        (r'\\infty', r'infinity'),
        (r'\\in\b', r'in'),
        (r'\\notin\b', r'not in'),
        (r'\\subset\b', r'subset'),
        (r'\\subseteq\b', r'subseteq'),
        (r'\\setminus', r'\\'),
        (r'\\cup', r'union'),
        (r'\\cap', r'intersect'),
        (r'\\left\(', r'('),
        (r'\\right\)', r')'),
        (r'\\left\[', r'['),
        (r'\\right\]', r']'),
        (r'\\left\{', r'{'),
        (r'\\right\}', r'}'),
        (r'\\\{', r'{'),
        (r'\\\}', r'}'),
        (r'\\\$', r'$'),
        (r'\\\\', r'\n'),
        (r'&', r' '),
    ]
    for pattern, repl in replacements:
        text = re.sub(pattern, repl, text)

    # Subscripts and superscripts: x_i -> x[i], x^2 -> x^2
    text = re.sub(r'_\{([^}]+)\}', r'[\1]', text)
    text = re.sub(r'\^\{([^}]+)\}', r'^\1', text)

    # Clean redundant backslashes and whitespace
    text = re.sub(r'\\[a-zA-Z]+', '', text)
    text = re.sub(r'[ \t]+', ' ', text)
    return text.strip()

def strip_inline_formatting(line):
    """Strips bold, italic, code spans, links, math, and escapes from a single line."""
    # 1. Images (![alt](url)) -> [alt]
    line = re.sub(r'!\[([^\]]*)\]\([^)]+\)', r'[\1]', line)

    # 2. Links ([text](url)) -> text
    line = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', line)

    # 3. Multi-backtick inline spans (e.g. ```` ``` ` ``` ```` -> ` or `` ` `` -> `)
    line = re.sub(r'``+\s*`\s*``+', r'`', line)
    line = re.sub(r'``+([^`]+)``+', r'\1', line)

    # Protect inline code
    code_spans = []
    def save_code(match):
        code_spans.append(match.group(1))
        return f"__CODE_SPAN_{len(code_spans)-1}__"
    line = re.sub(r'`([^`]+)`', save_code, line)

    # 4. Inline Math ($math$)
    def replace_inline_math(match):
        return clean_latex_math(match.group(1))
    line = re.sub(r'\$([^$]+)\$', replace_inline_math, line)

    # Restore inline code (as stripped code)
    def restore_code(match):
        idx = int(match.group(1))
        return code_spans[idx]
    line = re.sub(r'__CODE_SPAN_(\d+)__', restore_code, line)

    # 6. Bold & Italics
    line = re.sub(r'\*\*\*([^*]+)\*\*\*', r'\1', line)
    line = re.sub(r'___([^_]+)___', r'\1', line)
    # Bold with ** or __
    line = re.sub(r'\*\*([^*]+)\*\*', r'\1', line)
    line = re.sub(r'__([^_]+)__', r'\1', line)
    # Italics with * or _
    line = re.sub(r'(?<!\*)\*([^*\s][^*]*[^*\s]|\w)\*(?!\*)', r'\1', line)
    line = re.sub(r'(?<![a-zA-Z0-9_])_([^_]+)_(?![a-zA-Z0-9_])', r'\1', line)

    # 7. Strikethrough (~~text~~)
    line = re.sub(r'~~([^~]+)~~', r'\1', line)

    # 8. Stray LaTeX macros in prose
    line = re.sub(r'\\(dots|cdots|ldots)', r'...', line)

    # 9. Markdown Escapes (\*, \_, \[, \], \(, \), \$, \#, \&, \-, \+, \.)
    line = re.sub(r'\\([*_{}\[\]()#+\-.!$~`&|])', r'\1', line)

    # 9. HTML Entities
    html_entities = [
        ('&nbsp;', ' '),
        ('&lt;', '<'),
        ('&gt;', '>'),
        ('&amp;', '&'),
        ('&quot;', '"'),
        ('&apos;', "'"),
        ('&times;', '*'),
        ('&le;', '<='),
        ('&ge;', '>='),
        ('&ne;', '!='),
    ]
    for ent, val in html_entities:
        line = line.replace(ent, val)

    # 10. HTML tags (<br>, <br/>, <div>, </span>, etc.)
    line = re.sub(r'<br\s*/?>', '\n', line, flags=re.IGNORECASE)
    line = re.sub(r'<[^>]+>', '', line)

    return line

def clean_table_line(line):
    """Cleans markdown decoration within ASCII/box tables while preserving table layout."""
    # Strip markdown bolding within table cells (e.g., │ **1.00x** │ -> │ 1.00x │)
    line = re.sub(r'\*\*([^*]+)\*\*', r'\1', line)
    # Strip markdown backticks in table cells (e.g., │ `src/main.c` │ -> │ src/main.c │)
    line = re.sub(r'`([^`]+)`', r'\1', line)
    # Strip math in table cells (e.g., │ $O(K)$ │ -> │ O(K) │)
    line = re.sub(r'\$([^$]+)\$', lambda m: clean_latex_math(m.group(1)), line)
    return line

def strip_markdown(content):
    """Processes entire markdown string and returns clean plain text."""
    lines = content.splitlines()
    output_lines = []
    
    in_code_block = False
    in_math_block = False
    math_buffer = []

    for line in lines:
        stripped_line = line.strip()

        # Handle Block Math ($$...$$)
        if stripped_line.startswith('$$') and stripped_line.endswith('$$') and len(stripped_line) > 4:
            math_expr = stripped_line[2:-2]
            output_lines.append(clean_latex_math(math_expr))
            continue
        elif stripped_line.startswith('$$'):
            if in_math_block:
                in_math_block = False
                cleaned_math = clean_latex_math('\n'.join(math_buffer))
                output_lines.append(cleaned_math)
                math_buffer = []
            else:
                in_math_block = True
                math_buffer = [stripped_line[2:]]
            continue
        elif in_math_block:
            if stripped_line.endswith('$$'):
                in_math_block = False
                math_buffer.append(stripped_line[:-2])
                cleaned_math = clean_latex_math('\n'.join(math_buffer))
                output_lines.append(cleaned_math)
                math_buffer = []
            else:
                math_buffer.append(line)
            continue

        # Handle Code Fences (```lang ... ```)
        if stripped_line.startswith('```'):
            in_code_block = not in_code_block
            continue

        # If inside a code block:
        if in_code_block:
            # Check if this is an ASCII / box table or TOC listing that contains markdown styling
            if any(box_char in line for box_char in ['┌', '├', '└', '│', '┬', '┴', '┼', '|', '...']):
                output_lines.append(clean_table_line(line))
            else:
                # Raw code snippet (C, Moon, bytecode) - keep indentation and syntax exact
                output_lines.append(line)
            continue

        # Handle standalone backslash lines (line break markers in Markdown)
        if stripped_line == '\\':
            output_lines.append('')
            continue

        # Strip trailing backslashes used for hard line breaks in prose
        if line.endswith('\\'):
            line = line[:-1].rstrip()

        # Handle Horizontal Rules (---, ***, ___)
        if re.match(r'^(\-{3,}|\*{3,}|_{3,})$', stripped_line):
            output_lines.append('------------------------------------------------------------------------')
            continue

        # Handle Blockquote Callouts (> [!NOTE], > text)
        if stripped_line.startswith('>'):
            match_callout = re.match(r'^>\s*\[!([A-Z]+)\]\s*(.*)', stripped_line)
            if match_callout:
                callout_type = match_callout.group(1)
                rest = match_callout.group(2)
                line = f"{callout_type}: {rest}".strip()
            else:
                line = re.sub(r'^>\s?', '', line)

        # Handle Headers (# Header)
        header_match = re.match(r'^(#{1,6})\s+(.*)$', line)
        if header_match:
            header_text = header_match.group(2).strip()
            line = header_text

        # Strip all inline markdown formatting
        line = strip_inline_formatting(line)

        output_lines.append(line)

    # Post-process: normalize consecutive empty lines (at most 2 consecutive blank lines)
    final_lines = []
    consecutive_empty = 0

    for l in output_lines:
        if not l.strip():
            consecutive_empty += 1
            if consecutive_empty <= 2:
                final_lines.append('')
        else:
            consecutive_empty = 0
            final_lines.append(l.rstrip())

    return '\n'.join(final_lines) + '\n'

def main():
    if len(sys.argv) < 2:
        input_path = '/home/emrys/moon/docs/MOON-v3.md'
        output_path = '/home/emrys/moon/docs/MOON-v3.txt'
    else:
        input_path = sys.argv[1]
        output_path = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(input_path)[0] + '.txt'

    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' does not exist.")
        sys.exit(1)

    print(f"Reading '{input_path}'...")
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    print("Stripping all markdown syntax...")
    clean_text = strip_markdown(content)

    print(f"Writing clean text to '{output_path}'...")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(clean_text)

    in_size = os.path.getsize(input_path)
    out_size = os.path.getsize(output_path)
    print(f"Success! Processed {len(content.splitlines()):,} lines ({in_size:,} bytes) -> {len(clean_text.splitlines()):,} lines ({out_size:,} bytes).")

if __name__ == '__main__':
    main()
