import csv

with open('data/export/top_directors_merged.csv', newline='', encoding='utf-8') as infile, \
     open('data/export/top_directors_clean.csv', 'w', newline='', encoding='utf-8') as outfile:
    
    reader = csv.reader(infile)
    writer = csv.writer(outfile, quoting=csv.QUOTE_ALL)
    
    header = next(reader)
    writer.writerow(header)
    
    for row in reader:
        if len(row) < 2:
            continue  # skip malformed rows
        # join extra fields if a comma split the name incorrectly
        name = ','.join(row[:-1]).strip()
        count = row[-1].strip()
        writer.writerow([name, count])
