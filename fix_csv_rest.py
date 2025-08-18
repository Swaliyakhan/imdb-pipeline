import csv

files = [
    "data/export/director_genres_merged.csv",
    "data/export/director_yearly_counts_merged.csv"
]

for infile_path in files:
    outfile_path = infile_path.replace("_merged.csv", "_clean.csv")
    with open(infile_path, newline='', encoding='utf-8') as infile, \
         open(outfile_path, 'w', newline='', encoding='utf-8') as outfile:
        
        reader = csv.reader(infile)
        writer = csv.writer(outfile, quoting=csv.QUOTE_ALL)
        
        # write header
        header = next(reader)
        writer.writerow(header)
        
        for row in reader:
            if len(row) < 2:
                continue  # skip malformed rows
            # join extra fields if a comma split a name or value incorrectly
            cleaned_row = [','.join(row[:-1]).strip(), row[-1].strip()]
            writer.writerow(cleaned_row)

print("Cleaning complete for all files.")
