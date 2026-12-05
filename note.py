Note={13,12,16,9,13,20,18}

with open("Note.txt", 'w', encoding="utf-8") as test:
    for element in Note:
        test.write(f'{element}\n')

    
