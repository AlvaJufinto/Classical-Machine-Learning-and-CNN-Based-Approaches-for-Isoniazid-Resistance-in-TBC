import pandas as pd
import os

# Define the file paths
input_file = "dataset/BVBRC_genome_amr.csv"
output_csv = "dataset/balanced_metadata.csv"
output_ids = "dataset/genome_ids.txt"

print("Loading data...")
df = pd.read_csv(input_file)

print(f"Total rows in raw data: {len(df)}")

# Ensure we only look at rows with 'Susceptible' or 'Resistant'
valid_phenotypes = ['Susceptible', 'Resistant']
df = df[df['Resistant Phenotype'].isin(valid_phenotypes)]

#Cek ada genome id yang hasilnya beda ga
conflict = df.groupby('Genome ID')['Resistant Phenotype'].nunique()
print(f"Genome dengan hasil konflik: {(conflict > 1).sum()}")

conflict_ids= conflict[conflict > 1].index
df = df[~df['Genome ID'].isin(conflict_ids)]
print(f"Sisa data setelah buang konflik: {len(df)}")

# SANGAT PENTING: Hapus duplikat berdasarkan 'Genome ID' 
df = df.drop_duplicates(subset=['Genome ID'])
print(f"Sisa data setelah buang duplikat: {len(df)}")
# Karena 1 bakteri bisa dites berkali-kali dengan metode berbeda di database
# Count occurrences
counts = df['Resistant Phenotype'].value_counts()
print("\nPhenotype counts before balancing:")
print(counts)

# Let's target 9500 for each, or the minimum of the two classes if one is less than 9500
target_n = min(9500, counts.min())

print(f"\nBalancing to {target_n} samples per class...")

# Separate the classes
df_res = df[df['Resistant Phenotype'] == 'Resistant']
df_sus = df[df['Resistant Phenotype'] == 'Susceptible']

# Sample
df_res_sampled = df_res.sample(n=target_n, random_state=42)
df_sus_sampled = df_sus.sample(n=target_n, random_state=42)

# Combine and shuffle
df_balanced = pd.concat([df_res_sampled, df_sus_sampled]).sample(frac=1, random_state=42).reset_index(drop=True)

print(f"Total rows in balanced data: {len(df_balanced)}")

# Save to CSV
df_balanced.to_csv(output_csv, index=False)
print(f"Saved balanced metadata to {output_csv}")

# Save just the Genome IDs for bulk download
# BV-BRC Genome IDs are in the 'Genome ID' column.
genome_ids = df_balanced['Genome ID'].dropna().unique()
with open(output_ids, 'w') as f:
    for gid in genome_ids:
        f.write(f"{gid}\n")

print(f"Saved {len(genome_ids)} unique Genome IDs to {output_ids}")
print("Ready for the next step!")
