"""Entry for make.fun: Cat Hotel Review, One Line, No Mercy. Writes the entry to /output/entry.txt."""
import os
ENTRY = "One star. The bed was warm, the minibar was a tin of tuna, and the staff knocked at dawn to ask if I had seen myself."
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
    fh.write(ENTRY)
print('wrote', len(ENTRY), 'characters')
