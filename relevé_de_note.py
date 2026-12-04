notes=[8, 12, 15.5, 10, 14, 5.5]
with open('relevé_de_note.txt', 'w', encoding='utf-8') as f:
    for element in notes:
        f.write(f'{element}\n')

