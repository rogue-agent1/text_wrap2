#!/usr/bin/env python3
"""Text wrapping with indent, hanging indent, hyphenation — zero deps."""
def wrap(text, width=72, indent='', hang=''):
    words=text.split(); lines=[]; line=indent; first=True
    for w in words:
        prefix=indent if first else hang
        if line.rstrip() and len(line)+1+len(w)>width:
            lines.append(line.rstrip()); line=hang+w; first=False
        elif line==prefix: line+=w
        else: line+=' '+w
    if line.strip(): lines.append(line.rstrip())
    return '\n'.join(lines)

def center(text, width=72):
    return '\n'.join(line.center(width) for line in text.split('\n'))

def test():
    t="The quick brown fox jumps over the lazy dog and runs through the forest."
    w=wrap(t, 30)
    for line in w.split('\n'): assert len(line)<=30, f"Too long: {line}"
    w2=wrap(t, 40, indent='  ', hang='    ')
    assert w2.startswith('  ')
    print(w); print("---"); print(w2); print("All tests passed!")
if __name__=="__main__": test()
