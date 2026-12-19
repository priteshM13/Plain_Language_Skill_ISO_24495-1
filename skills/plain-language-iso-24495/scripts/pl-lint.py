#!/usr/bin/env python3
"""pl-lint: a small plain language linter. Standard library only, no network.
Requires Python 3.

It advises. It never blocks: exit code 0 unless the input file is missing.
Passive voice and hidden verb checks are heuristics: expect false hits and misses.
"""
import re
import sys

MAX_WORDS = 25

# complex phrase -> plain alternative (longer phrases first)
COMPLEX = {
    'in order to': 'to', 'in the event that': 'if', 'prior to': 'before',
    'with regard to': 'about', 'due to the fact that': 'because',
    'utilize': 'use', 'utilise': 'use', 'commence': 'start',
    'approximately': 'about', 'terminate': 'end', 'assistance': 'help',
    'subsequent to': 'after', 'endeavor': 'try', 'endeavour': 'try',
    'ascertain': 'find out', 'facilitate': 'help', 'additional': 'more',
    'sufficient': 'enough', 'purchase': 'buy', 'require': 'need',
}

LIGHT_VERBS = r'(?:make|makes|made|making|give|gives|gave|giving|perform|performs|performed|performing|conduct|conducts|conducted|conducting)'
NOMINAL = re.compile(
    r'\b' + LIGHT_VERBS + r'\s+(?:an?|the)?\s*(?:\w+\s+)?(\w+(?:tion|sion|ment|ance|ence))\b', re.I)
BE = r'(?:am|is|are|was|were|be|been|being)'
# heuristic: a form of "be", an optional adverb, then a word ending in -ed or -en
PASSIVE = re.compile(r'\b' + BE + r'\s+(?:\w+ly\s+)?(\w+(?:ed|en))\b', re.I)
# words ending in -ed/-en that are usually not participles
PASSIVE_SKIP = {'need', 'been', 'seen', 'often', 'open', 'even', 'then', 'when', 'between',
                'children', 'women', 'men', 'ten', 'green', 'screen', 'token', 'driven'}


def split_sentences(text):
    text = re.sub(r'```.*?```', ' ', text, flags=re.S)  # skip code blocks
    text = re.sub(r'`[^`]*`', ' ', text)  # skip inline code
    text = re.sub(r'^\s*---\s*\n.*?\n---\s*\n', '', text, flags=re.S)  # skip front matter
    out = []
    text = text.replace('**', '')
    for block in text.split('\n'):  # one line = one block (list items, headings)
        block = re.sub(r'^\s*(?:#+|[-*+]|\d+[.)]|>)\s*', '', block, flags=re.M)
        block = re.sub(r'\s+', ' ', block).strip()
        if not block:
            continue
        out.extend(s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z"(\[])', block) if s.strip())
    return out


def words(sentence):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", sentence)


def check_sentence(s):
    notes = []
    n = len(words(s))
    if n > MAX_WORDS:
        notes.append('long: %d words (limit %d)' % (n, MAX_WORDS))
    for m in PASSIVE.finditer(s):
        if m.group(1).lower() not in PASSIVE_SKIP:
            notes.append('likely passive (heuristic): "%s"' % m.group(0))
    low = s.lower()
    for phrase, plain in COMPLEX.items():
        if re.search(r'\b' + re.escape(phrase) + r'\b', low):
            notes.append('complex word: "%s" -> "%s"' % (phrase, plain))
    for m in NOMINAL.finditer(s):
        notes.append('likely hidden verb: "%s" (use the verb)' % m.group(0))
    return n, notes


def lint(text):
    sentences = split_sentences(text)
    counts = {'long': 0, 'passive': 0, 'complex': 0, 'hidden verb': 0}
    total = 0
    lines = []
    for s in sentences:
        n, notes = check_sentence(s)
        total += n
        for note in notes:
            key = ('long' if note.startswith('long') else 'passive' if 'passive' in note
                   else 'complex' if note.startswith('complex') else 'hidden verb')
            counts[key] += 1
        if notes:
            short = s if len(s) <= 90 else s[:87] + '...'
            lines.append('- "%s"' % short)
            lines.extend('    ' + x for x in notes)
    avg = total / len(sentences) if sentences else 0
    lines.append('')
    lines.append('Summary: %d sentences, average %.1f words per sentence' % (len(sentences), avg))
    lines.append('  long: %(long)d, likely passive: %(passive)d, complex words: %(complex)d, '
                 'likely hidden verbs: %(hidden verb)d' % counts)
    lines.append('  Passive and hidden verb checks are heuristics. Use them as hints.')
    return '\n'.join(lines), counts, avg


def self_test():
    _, c, _ = lint('We utilize the tool in order to start. The form was completed by the user.')
    assert c['complex'] == 2 and c['passive'] == 1, c
    _, c, _ = lint('We make a decision on Friday. You give consideration to the plan.')
    assert c['hidden verb'] == 2, c
    _, c, _ = lint('Send the form. We reply in 10 days.')
    assert sum(c.values()) == 0, c
    _, c, _ = lint(' '.join(['word'] * 30) + '.')
    assert c['long'] == 1, c
    print('OK')


def main(argv):
    if '--self-test' in argv:
        self_test()
        return 0
    paths = [a for a in argv if not a.startswith('--')]
    try:
        text = open(paths[0], encoding='utf-8').read() if paths else sys.stdin.read()
    except OSError as e:
        print('pl-lint: cannot read file: %s' % e, file=sys.stderr)
        return 1
    print(lint(text)[0])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
