<!-- @format -->

# Comparative Study of Classical Machine Learning and CNN-Based Approaches for Isoniazid Resistance Prediction in _Mycobacterium tuberculosis_ Using _katG_ and _inhA_ Gene Sequences

## Overview

This project presents a comparative study of classical machine learning and CNN-based approaches for predicting isoniazid resistance in _Mycobacterium tuberculosis_ using genomic sequence data.

The study focuses specifically on the _katG_ and _inhA_ gene sequences, which are commonly associated with isoniazid resistance mechanisms in tuberculosis.

The project includes:

- Dataset collection and preprocessing
- Data balancing and cleaning
- Gene sequence extraction from BV-BRC
- TF-IDF-based classical machine learning models
- CNN-based genomic sequence classification
- Comparative evaluation using standard classification metrics

---

## Introduction

Tuberculosis (TB) remains one of the most significant infectious diseases worldwide and continues to pose a major global health challenge. The disease is caused by _Mycobacterium tuberculosis_ and affects millions of people every year. One of the major concerns in TB treatment is the emergence of antibiotic-resistant strains, which reduce treatment effectiveness and increase mortality rates.

Among first-line anti-tuberculosis drugs, isoniazid is one of the most commonly used antibiotics. However, resistance to isoniazid has become increasingly prevalent in many regions. Detecting resistance early is important because delayed identification may lead to treatment failure, prolonged infection, and further transmission of resistant strains.

Previous biological studies have shown that mutations in the _katG_ and _inhA_ genes are strongly associated with isoniazid resistance in _Mycobacterium tuberculosis_. These genes play important roles in the biological mechanism of isoniazid activity and resistance development.

## kaTG and inHa

The _katG_ gene encodes a catalase-peroxidase enzyme that activates isoniazid inside the bacterial cell. Isoniazid itself is considered a prodrug, meaning that it must first be activated before it can inhibit bacterial growth. Mutations in the _katG_ gene, particularly loss-of-function mutations, may reduce the activation of isoniazid and consequently decrease the effectiveness of the antibiotic. One of the most commonly reported mutations is associated with reduced catalase-peroxidase activity, which contributes to high-level isoniazid resistance.

The _inhA_ gene is involved in the synthesis of mycolic acids, which are essential components of the _Mycobacterium tuberculosis_ cell wall. Activated isoniazid targets the InhA enzyme to inhibit mycolic acid synthesis, ultimately disrupting bacterial cell wall formation. Mutations in the _inhA_ gene or its promoter region may alter the target interaction and reduce susceptibility to isoniazid, often contributing to low-level resistance.

Because both _katG_ and _inhA_ are directly associated with the mechanism of isoniazid activation and inhibition, these genes are widely recognized as important biomarkers for genomic-based resistance prediction. Consequently, this study focuses specifically on the analysis of _katG_ and _inhA_ gene sequences for classifying isoniazid resistance in _Mycobacterium tuberculosis_.

## Conclusion

With the increasing availability of genomic sequence data, machine learning and deep learning approaches have become promising methods for antimicrobial resistance prediction. These approaches can identify hidden patterns within DNA sequences and potentially assist genomic classification tasks more efficiently compared to traditional laboratory testing alone.

This project explores the use of classical machine learning models and CNN-based approaches for predicting isoniazid resistance using _katG_ and _inhA_ gene sequences.

---

<!--
## Related Work

Recent studies have explored the application of machine learning and deep learning techniques for antimicrobial resistance prediction using genomic data. Traditional machine learning models such as Logistic Regression, Support Vector Machines (SVM), and Random Forest are commonly used due to their effectiveness and relatively low computational requirements.

In addition to classical approaches, deep learning models such as Convolutional Neural Networks (CNN), Recurrent Neural Networks (RNN), and transformer-based architectures including DNABERT have also been applied to genomic sequence classification tasks. These models are capable of learning sequential and contextual patterns directly from biological sequences.

Several tuberculosis-related studies have specifically investigated genomic mutations associated with resistance to anti-tuberculosis drugs, including isoniazid and rifampicin. Genes such as _katG_, _inhA_, and _rpoB_ are widely recognized as important markers related to resistance mechanisms.

Although deep learning methods have shown promising performance in genomic prediction tasks, classical machine learning models combined with feature extraction techniques such as TF-IDF may still achieve competitive results, especially for medium-sized datasets and computationally constrained environments.

This study compares classical machine learning approaches and CNN-based models to evaluate their effectiveness for genomic-based isoniazid resistance prediction in _Mycobacterium tuberculosis_.

----->

## Research Objective

The objective of this research is to evaluate the effectiveness of classical machine learning and CNN-based approaches for predicting isoniazid resistance in _Mycobacterium tuberculosis_ using _katG_ and _inhA_ genomic sequences.

---

## Dataset Source

Dataset source:

- BV-BRC (Bacterial and Viral Bioinformatics Resource Center)

Initial AMR phenotype dataset:

```text
https://www.bv-brc.org/view/Taxonomy/1763#view_tab=amr&filter=and(eq(evidence,%22Laboratory%20Method%22),eq(antibiotic,%22isoniazid%22))
```

The initial dataset contains antimicrobial resistance phenotype information for _Mycobacterium tuberculosis_ against isoniazid, including:

- Genome IDs
- Resistance labels
- Laboratory evidence
- Antibiotic metadata

The dataset initially contained approximately:

- ~9.6k resistant samples
- ~15k susceptible samples

To reduce class imbalance, the dataset was balanced during preprocessing.

---

## Sequence Retrieval

The AMR phenotype dataset from BV-BRC does not directly provide processed gene sequence datasets for machine learning tasks. Therefore, genomic sequences needed to be collected separately using genome IDs.

Gene sequences were retrieved through the BV-BRC FASTA content endpoint.

Example FASTA request:

```text
https://www.bv-brc.org/view/FASTA/dna/?in(genome_id,(1773.21422))
```

Each FASTA response contains large genomic DNA sequences for a bacterial genome. These sequences can be extremely long because they represent substantial portions of the bacterial genetic material.

Instead of using the entire genome sequence directly, this project focuses specifically on extracting sequences related to:

- _katG_
- _inhA_

These genes were selected because they are strongly associated with isoniazid resistance mechanisms.

The sequence collection pipeline:

1. Extract genome IDs from the balanced AMR metadata
2. Query FASTA genomic content using genome IDs
3. Identify _katG_ and _inhA_ sequences
4. Store extracted sequences into raw sequence datasets
5. Merge genomic sequences with resistance labels
6. Remove missing or incomplete entries

This process produced the final cleaned genomic sequence dataset used for machine learning and CNN experiments.

---

## Dataset Preparation

### Initial Dataset

The original dataset contained:

- Resistant samples
- Susceptible samples
- Genome IDs
- AMR phenotype information

### Data Cleaning

Several preprocessing and cleaning steps were performed:

- Removed conflicting genome labels
- Removed duplicate genome IDs
- Balanced resistant and susceptible classes
- Removed missing gene sequence values
- Filtered valid _katG_ and _inhA_ sequences only

### Final Dataset

Final usable dataset after preprocessing:

| Dataset                | Samples |
| ---------------------- | ------- |
| Balanced metadata      | 15,396  |
| Final sequence dataset | 12,922  |

---

## Gene Sequence Collection

Gene sequences were retrieved using genome IDs from the BV-BRC FASTA endpoint.

Example FASTA query:

```text
https://www.bv-brc.org/view/FASTA/dna/?in(genome_id,(1773.21422))
```

The extraction pipeline retrieves:

- _katG_ gene sequences
- _inhA_ gene sequences

The sequences were then merged with AMR phenotype labels.

---

## Models Used

### Classical Machine Learning

- Logistic Regression
- Linear SVM
- SGDClassifier

Feature extraction:

- TF-IDF

### Deep Learning

- 1D Convolutional Neural Network (CNN)

---

## CNN Architecture

```python
model = Sequential([
    Embedding(input_dim=len(tokenizer.word_index)+1, output_dim=128),
    Conv1D(128, 5, activation='relu'),
    GlobalMaxPooling1D(),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid')
])
```

---

## Evaluation Metrics

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

---

## Project Structure

```bash
.
├── dataset/
│   ├── BVBRC_genome_amr.csv
│   ├── balanced_metadata.csv
│   ├── final_dataset.csv
│   ├── raw_sequences.csv
│   └── genome_ids.txt
│
├── balance_data.py
├── download_genes.py
├── main.ipynb
├── model.ipynb
└── model2.ipynb
```

---

## File Description

### Dataset Files

| File                    | Description                              |
| ----------------------- | ---------------------------------------- |
| `BVBRC_genome_amr.csv`  | Raw AMR dataset downloaded from BV-BRC   |
| `balanced_metadata.csv` | Balanced metadata after preprocessing    |
| `genome_ids.txt`        | Genome IDs used for sequence extraction  |
| `raw_sequences.csv`     | Raw extracted sequences with null values |
| `final_dataset.csv`     | Final cleaned dataset used for training  |

### Scripts and Notebooks

| File                | Description                          |
| ------------------- | ------------------------------------ |
| `balance_data.py`   | Dataset balancing and preprocessing  |
| `download_genes.py` | Gene sequence extraction from BV-BRC |
| `main.ipynb`        | Dataset cleaning and merging         |
| `model.ipynb`       | Classical ML experiments             |
| `model2.ipynb`      | CNN experiments                      |

---

## Installation

Clone the repository:

```bash
git clone https://github.com/AlvaJufinto/Classical-Machine-Learning-and-CNN-Based-Approaches-for-Isoniazid-Resistance-in-TBC.git
```

Install dependencies:

```bash
pip install pandas numpy scikit-learn tensorflow matplotlib seaborn biopython
```

---

## Usage

### 1. Balance and preprocess metadata

```bash
python balance_data.py
```

### 2. Download gene sequences

```bash
python download_genes.py
```

### 3. Open notebooks

```bash
jupyter notebook
```

Main notebooks:

- `main.ipynb`
- `model.ipynb`
- `model2.ipynb`

---

## Future Work

Possible future improvements:

- DNABERT implementation
- k-mer tokenization
- Hyperparameter tuning
- Additional antibiotics
- Multi-gene analysis
- Explainable AI approaches

---

## Notes

- This project is intended for research and educational purposes.
- The models are not intended for clinical deployment.
- Results may vary depending on preprocessing configuration and dataset balancing.

---

## Authors

- Jefferson Gautama Swanto (Computer Science BINUS University)
- Stanislaus Alva Jufinto (Computer Science BINUS University)

---
