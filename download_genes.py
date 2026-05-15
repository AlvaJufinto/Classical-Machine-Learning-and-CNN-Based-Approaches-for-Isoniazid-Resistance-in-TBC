import requests
import pandas as pd
import time

import re

def download_genes(genome_ids):
    url = "https://www.bv-brc.org/api/genome_feature/"
    # Menggunakan header FASTA sesuai rekomendasi dokumentasi API resmi BV-BRC
    headers = {
        "Accept": "application/dna+fasta",
        "Content-Type": "application/rqlquery+x-www-form-urlencoded"
    }
    
    all_data = []
    chunk_size = 200  # Kurangi chunk size sedikit agar lebih aman dengan FASTA
    total_chunks = (len(genome_ids) // chunk_size) + 1
    
    print(f"Mulai mendownload gen katG dan inhA untuk {len(genome_ids)} genomes...")
    print(f"Total antrean: {total_chunks} batch.")
    
    for i in range(0, len(genome_ids), chunk_size):
        chunk = genome_ids[i:i+chunk_size]
        id_str = ",".join(chunk)
        batch_num = i // chunk_size + 1
        # Query menggunakan 'eq' dengan wildcard (*) untuk mendeteksi product name
        query = f"in(genome_id,({id_str}))&or(eq(product,*Catalase-peroxidase*),eq(product,*enoyl*reductase*))&limit(25000)"
        
        print(f"[{time.strftime('%H:%M:%S')}] Mengirim request Batch {batch_num}/{total_chunks}... ", end="", flush=True)
        
        max_retries = 3
        for attempt in range(max_retries):
            try:
                # WAJIB ADA TIMEOUT! Tanpa ini, kalau server BV-BRC ngelag, script bakal nge-hang abadi (stuck).
                response = requests.post(url, headers=headers, data=query, timeout=60)
                print(f"Status: {response.status_code}")
                break
            except requests.exceptions.Timeout:
                print(f"\n[TIMEOUT] Server BV-BRC tidak merespon di attempt {attempt+1}. Coba lagi...", end=" ")
            except Exception as e:
                print(f"\n[ERROR] {e} di attempt {attempt+1}. Coba lagi...", end=" ")
            
            time.sleep(3) # Tunggu 3 detik sebelum retry
        else:
            print(f"Gagal total untuk Batch {batch_num}. Skip ke batch berikutnya.")
            continue # Lanjut ke batch berikutnya
            
        if response.status_code == 200:
            fasta_text = response.text.strip()
            # Pisahkan berdasarkan simbol '>' (format FASTA)
            sequences = fasta_text.split('>')
            for seq_block in sequences:
                if not seq_block.strip(): continue
                lines = seq_block.strip().split('\n')
                header = lines[0].lower()
                seq = "".join(lines[1:])
                
                # Ekstrak Genome ID dari header menggunakan Regex (format: angka.angka, contoh: 1773.19906)
                match = re.search(r'(\d{4,7}\.\d+)', header)
                gid = match.group(1) if match else None
                
                # Filter manual
                label = None
                if 'catalase-peroxidase' in header or 'katg' in header:
                    label = 'katG'
                elif 'inha' in header or ('enoyl' in header and 'reductase' in header and 'acyl-carrier-protein' in header):
                    label = 'inhA'
                    
                if label and gid:
                    all_data.append({
                        "Genome ID": gid,
                        "Gene": label,
                        "Sequence": seq
                    })
        else:
            print(f"Error pada batch {i//chunk_size + 1}. Status code: {response.status_code}")
            
        print(f"Batch {i//chunk_size + 1}/{total_chunks} selesai. Total sekuens yang berhasil didapat sejauh ini: {len(all_data)}")
        
        # Jeda 1 detik antar request agar kita tidak di-banned (Rate Limiting)
        time.sleep(1)
        
    return pd.DataFrame(all_data)

if __name__ == "__main__":
    # 1. Baca ID dari file
    print("Membaca file genome_ids.txt...")
    with open("genome_ids.txt") as f:
        ids = [line.strip() for line in f if line.strip()]
            
    # 2. Download gen
    df_genes = download_genes(ids)
    
    print("\nMemformat data menjadi 1 baris per Genome ID (Pivot)...")
    # Buang duplikat seandainya ada 1 genome yang punya 2 anotasi katG (bisa terjadi di database)
    df_genes = df_genes.drop_duplicates(subset=['Genome ID', 'Gene'])
    
    # Putar data (Pivot) agar katG dan inhA menjadi kolom
    df_pivot = df_genes.pivot(index='Genome ID', columns='Gene', values='Sequence').reset_index()
    
    # 3. Simpan hasilnya
    output_file = "dataset/raw_sequences.csv"
    df_pivot.to_csv(output_file, index=False)
    print(f"\nSelesai! Berhasil menyimpan data ke {output_file}")
    
    # Quick check
    print("\nPreview data:")
    print(df_pivot.head())
    print(df_pivot.info())
