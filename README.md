# BioSeqLens AI — Phase 1 Prototype

A beginner-friendly DNA sequence analysis web app.

## Phase 1 features
- Paste a DNA sequence or upload one FASTA record
- Validate DNA input (A, T, G, C only)
- Calculate sequence length
- Calculate A/T/G/C counts and percentages
- Calculate GC content
- Display a nucleotide-count chart
- Download composition results as CSV

## Setup
Use Python 3.10 or newer.

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run:
```bash
streamlit run app.py
```

Open the local URL shown in the terminal (usually http://localhost:8501).

## Test
Paste:
```text
ATGCGCAT
```

Expected:
- Length: 8 bp
- A: 2, T: 2, G: 2, C: 2
- GC content: 50.00%

## Current limitations
- Accepts only A, T, G and C (not ambiguous IUPAC symbols).
- Supports one FASTA record per upload.
- No persistent database.
- AI explanation, translation, ORF detection and restriction analysis are not part of Phase 1 yet.
