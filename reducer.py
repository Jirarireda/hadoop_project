#!/usr/bin/env python3
import sys

current_word = None
current_count = 0

for line in sys.stdin:
    line = line.strip()
    word, count = line.split('\t', 1)
    count = int(count)

    # Same word → on additionne
    if current_word == word:
        current_count += count
    else:
        # Nouveau mot → on imprime le précédent
        if current_word:
            print('%s\t%s' % (current_word, current_count))
        current_word = word
        current_count = count

# Afficher le dernier mot
if current_word:
    print('%s\t%s' % (current_word, current_count))