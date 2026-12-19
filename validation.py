from Bio import SeqIO
from io import StringIO

VALID_DNA = set("ATGC")


def parse_input(raw_text: str):
    """Parse plain DNA text or a single-record FASTA."""

    text = (raw_text or "").strip()

    if not text:
        raise ValueError(
            "Please paste a DNA sequence or upload a FASTA file."
        )

    if text.startswith(">"):
        records = list(SeqIO.parse(StringIO(text), "fasta"))

        if not records:
            raise ValueError("Invalid FASTA format or no sequence found.")

        if len(records) > 1:
            raise ValueError(
                "Only one FASTA sequence is supported at a time."
            )

        sequence = str(records[0].seq).upper()
        sequence_id = records[0].id

    else:
        sequence = "".join(text.split()).upper()
        sequence_id = "Pasted_sequence"

    if not sequence:
        raise ValueError("DNA sequence is empty.")

    return sequence, sequence_id


def validate_dna(sequence: str):
    errors = []

    if not sequence:
        errors.append("DNA sequence is empty.")
        return errors

    invalid = sorted(set(sequence.upper()) - VALID_DNA)

    if invalid:
        errors.append(
            "Invalid character(s): "
            + ", ".join(repr(char) for char in invalid)
            + ". Only A, T, G and C are accepted."
        )

    return errors