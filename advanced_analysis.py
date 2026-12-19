from Bio.Seq import Seq


def transcribe_dna(dna):
    return str(Seq(dna).transcribe())


def reverse_complement(dna):
    return str(Seq(dna).reverse_complement())


def translate_dna(dna):
    usable_length = len(dna) - (len(dna) % 3)
    dna = dna[:usable_length]
    return str(Seq(dna).translate())


def detect_orfs(dna):
    results = []

    for strand_name, seq in [
        ("Forward", dna),
        ("Reverse", str(Seq(dna).reverse_complement()))
    ]:
        for frame in range(3):
            protein = str(
                Seq(seq[frame:]).translate(to_stop=False)
            )

            start = protein.find("M")

            while start != -1:
                stop = protein.find("*", start)

                if stop != -1:
                    results.append({
                        "Strand": strand_name,
                        "Frame": frame + 1,
                        "Protein": protein[start:stop + 1],
                        "Length": (stop - start) * 3
                    })

                start = protein.find("M", start + 1)

    return results
