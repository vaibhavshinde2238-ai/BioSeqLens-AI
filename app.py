st.set_page_config(
    page_title="BioSeqLens AI | DNA Analysis",
    page_icon="🧬",
    layout="wide"
)
import streamlit as st
import pandas as pd
import plotly.express as px
from advanced_analysis import (
    transcribe_dna,
    reverse_complement,
    translate_dna,
    detect_orfs
)

from validation import parse_input, validate_dna
from gc_analysis import analyze_composition

st.set_page_config(page_title="BioSeqLens AI", page_icon="🧬", layout="wide")

st.title("🧬 BioSeqLens AI")
st.caption("Accessible, explainable and reliable DNA sequence analysis")

st.subheader("1. Enter your DNA sequence")
uploaded_file = st.file_uploader("Upload a FASTA file", type=["fasta", "fa", "fna", "txt"])
sequence_text = st.text_area(
    "Or paste a DNA sequence here",
    placeholder="Example: ATGCGCAT",
    height=140
)

analyze_clicked = st.button("Analyze Sequence", type="primary", use_container_width=True)

if analyze_clicked:
    try:
        if uploaded_file is not None:
            raw_text = uploaded_file.getvalue().decode("utf-8")
            sequence, sequence_id = parse_input(raw_text)
        else:
            sequence, sequence_id = parse_input(sequence_text)

        errors = validate_dna(sequence)
        if errors:
            st.error("Input validation failed:")
            for error in errors:
                st.write(f"- {error}")
        else:
            results = analyze_composition(sequence)
            st.session_state["sequence"] = sequence
            st.session_state["sequence_id"] = sequence_id
            st.session_state["results"] = results
            st.success("DNA sequence validated successfully.")

    except UnicodeDecodeError:
        st.error("Could not read this file. Please upload a UTF-8 text FASTA file.")
    except ValueError as exc:
        st.error(str(exc))

if "results" in st.session_state:
    results = st.session_state["results"]
    st.divider()
    st.subheader("2. Analysis Overview")

    col1, col2, col3 = st.columns(3)
    col1.metric("Sequence Length", f'{results["length"]} bp')
    col2.metric("GC Content", f'{results["gc_percent"]:.2f}%')
    col3.metric("Validation", "Valid")

    st.subheader("3. Nucleotide Composition")
    df = pd.DataFrame({
        "Nucleotide": ["A", "T", "G", "C"],
        "Count": [results["counts"][base] for base in "ATGC"],
        "Percentage": [results["percentages"][base] for base in "ATGC"]
    })

    left, right = st.columns([1, 1])
    with left:
        st.dataframe(df, hide_index=True, use_container_width=True)
    with right:
        fig = px.bar(df, x="Nucleotide", y="Count", text="Count",
                     title="Nucleotide Counts")
        fig.update_layout(yaxis_title="Count", xaxis_title="Nucleotide")
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("4. Input Details")
    st.write(f'**Sequence ID:** {st.session_state["sequence_id"]}')
    st.code(st.session_state["sequence"], language=None)

    st.download_button(
        "Download results as CSV",
        data=df.to_csv(index=False),
        file_name="bioseqlens_composition.csv",
        mime="text/csv"
    )
else:
    st.info("Enter a sequence or upload a FASTA file, then click Analyze Sequence.")
    st.caption("Try the sample sequence: ATGCGCAT")


if "sequence" in st.session_state:
    dna = st.session_state["sequence"]

    st.subheader("DNA to RNA Transcription")
    st.code(transcribe_dna(dna))

    st.subheader("Reverse Complement")
    st.code(reverse_complement(dna))

    st.subheader("Protein Translation")
    st.code(translate_dna(dna))

    st.subheader("Open Reading Frame Detection")
    orfs = detect_orfs(dna)

    if orfs:
        st.dataframe(orfs, use_container_width=True)
    else:
        st.info("No complete ORFs detected.")
st.header("Advanced DNA Analysis")
st.header("Smart Biological Insights")

if "sequence" in st.session_state:
    dna = st.session_state["sequence"]

    gc = ((dna.count("G") + dna.count("C")) / len(dna)) * 100

    st.subheader("GC Content Interpretation")

    st.metric("GC Content", f"{gc:.2f}%")

    if gc < 35:
        st.info("Low GC content. This sequence is relatively AT-rich.")
    elif gc < 60:
        st.success("Moderate GC content. This sequence has a balanced GC composition.")
    else:
        st.warning("High GC content. This sequence is relatively GC-rich.")

    st.subheader("Sequence Summary")

    st.write(f"DNA Length: {len(dna)} base pairs")
    st.write(f"Adenine (A): {dna.count('A')}")
    st.write(f"Thymine (T): {dna.count('T')}")
    st.write(f"Guanine (G): {dna.count('G')}")
    st.write(f"Cytosine (C): {dna.count('C')}")

if "sequence" in st.session_state:
    dna = st.session_state["sequence"]

    st.subheader("DNA to RNA Transcription")
    st.code(transcribe_dna(dna))

    st.subheader("Reverse Complement")
    st.code(reverse_complement(dna))

    st.subheader("Protein Translation")
    st.code(translate_dna(dna))

    st.subheader("Open Reading Frame Detection")
    orfs = detect_orfs(dna)

    if orfs:
        st.dataframe(orfs, use_container_width=True)
    else:
        st.info("No complete ORFs detected.")
from fpdf import FPDF

st.header("Download DNA Analysis Report")

if "sequence" in st.session_state:
    dna = st.session_state["sequence"]

    gc = ((dna.count("G") + dna.count("C")) / len(dna)) * 100

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)

    pdf.cell(0, 10, "BioSeqLens AI - DNA Analysis Report", ln=True)

    pdf.set_font("Arial", size=12)

    pdf.cell(0, 10, f"DNA Sequence: {dna}", ln=True)
    pdf.cell(0, 10, f"Sequence Length: {len(dna)} bp", ln=True)
    pdf.cell(0, 10, f"GC Content: {gc:.2f}%", ln=True)

    pdf.cell(0, 10, f"Adenine (A): {dna.count('A')}", ln=True)
    pdf.cell(0, 10, f"Thymine (T): {dna.count('T')}", ln=True)
    pdf.cell(0, 10, f"Guanine (G): {dna.count('G')}", ln=True)
    pdf.cell(0, 10, f"Cytosine (C): {dna.count('C')}", ln=True)

    pdf.cell(0, 10, f"RNA: {transcribe_dna(dna)}", ln=True)
    pdf.cell(0, 10, f"Reverse Complement: {reverse_complement(dna)}", ln=True)
    pdf.cell(0, 10, f"Protein: {translate_dna(dna)}", ln=True)

    pdf_bytes = bytes(pdf.output())

    st.download_button(
        label="Download PDF Report",
        data=pdf_bytes,
        file_name="BioSeqLens_DNA_Report.pdf",
        mime="application/pdf"
    )
st.header("AI-Based DNA Sequence Interpretation")

if "sequence" in st.session_state:
    dna = st.session_state["sequence"]

    length = len(dna)
    gc = ((dna.count("G") + dna.count("C")) / length) * 100
    at = 100 - gc

    st.subheader("Scientific Interpretation")

    st.write(f"DNA sequence contains {length} nucleotides.")
    st.write(f"GC Content: {gc:.2f}%")
    st.write(f"AT Content: {at:.2f}%")

    if gc < 35:
        st.info("AT-rich sequence: relatively higher adenine and thymine.")
    elif gc <= 60:
        st.success("Moderate GC content: relatively balanced composition.")
    else:
        st.warning("GC-rich sequence: relatively higher guanine and cytosine.")

    if length < 100:
        st.caption("Short DNA sequence. Further analysis is needed for biological conclusions.")

    st.warning("This is composition-based interpretation, not gene or organism identification.")
    st.header("DNA Visualization Dashboard")

if "sequence" in st.session_state:
    dna = st.session_state["sequence"].upper()

    base_counts = {
        "Adenine (A)": dna.count("A"),
        "Thymine (T)": dna.count("T"),
        "Guanine (G)": dna.count("G"),
        "Cytosine (C)": dna.count("C")
    }

    gc_count = dna.count("G") + dna.count("C")
    at_count = dna.count("A") + dna.count("T")

    st.subheader("Nucleotide Composition Chart")
    st.bar_chart(base_counts)

    st.subheader("GC vs AT Composition")

    composition = {
        "GC": gc_count,
        "AT": at_count
    }

    st.bar_chart(composition)

    st.subheader("DNA Visual Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("DNA Length", f"{len(dna)} bp")
    col2.metric("GC Content", f"{(gc_count / len(dna)) * 100:.2f}%")
    col3.metric("AT Content", f"{(at_count / len(dna)) * 100:.2f}%")
    st.header("FASTA File Upload")

uploaded_file = st.file_uploader(
    "Upload DNA FASTA File",
    type=["fasta", "fa", "txt"]
)

if uploaded_file is not None:
    from Bio import SeqIO
    from io import StringIO

    file_content = uploaded_file.getvalue().decode("utf-8")

    try:
        records = list(SeqIO.parse(StringIO(file_content), "fasta"))

        if records:
            selected_record = records[0]
            fasta_dna = str(selected_record.seq).upper()

            st.success("FASTA file uploaded successfully!")

            st.write("Sequence ID:", selected_record.id)
            st.write("DNA Length:", len(fasta_dna), "bp")

            st.subheader("Uploaded DNA Sequence")
            st.code(fasta_dna)

            st.subheader("Automatic Analysis")

            gc = ((fasta_dna.count("G") + fasta_dna.count("C")) / len(fasta_dna)) * 100 if fasta_dna else 0

            st.metric("GC Content", f"{gc:.2f}%")

            st.write("RNA:", transcribe_dna(fasta_dna))
            st.write("Reverse Complement:", reverse_complement(fasta_dna))
            st.write("Protein:", translate_dna(fasta_dna))

        else:
            st.error("No FASTA sequence found in the uploaded file.")

    except Exception as e:
        st.error(f"Error reading FASTA file: {e}")
