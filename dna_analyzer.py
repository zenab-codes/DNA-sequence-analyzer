# DNA SEQUENCE ANALYSER

# Step 1: Take DNA sequence from user
dna = input("Enter your DNA sequence: ")

# Step 2: Convert sequence into uppercase
dna = dna.upper()

# Step 3: Validate DNA sequence
valid_bases = "ATGC"
valid = True

for base in dna:
    if base not in valid_bases:
        valid = False
        break

# Step 4: Check whether DNA is valid
if valid and len(dna) > 0:

    print("\nValid DNA Sequence!")
    print("DNA Sequence:", dna)

    # Step 5: Calculate sequence length
    length = len(dna)
    print("Sequence Length:", length)

    # Step 6: Count nucleotides
    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")

    print("\nNucleotide Frequencies:")
    print("Adenine:", a)
    print("Thymine:", t)
    print("Guanine:", g)
    print("Cytosine:", c)

    # Step 7: Calculate GC content
    gc = g + c
    gc_content = round((gc / length) * 100, 2)

    print("\nGC Content:", gc_content, "%")

    # Step 8: Calculate AT content
    at = a + t
    at_content = round((at / length) * 100, 2)

    print("AT Content:", at_content, "%")

    # Step 9: Find complementary sequence
    complement = ""

    for base in dna:
        if base == "A":
            complement += "T"
        elif base == "T":
            complement += "A"
        elif base == "G":
            complement += "C"
        elif base == "C":
            complement += "G"

    print("\nComplementary sequence:", complement)

    # Step 10: Find reverse complement
    reverse_complement = complement[::-1]

    print("Reverse complement:", reverse_complement)

    # Step 11: Convert DNA into RNA
    rna = dna.replace("T", "U")

    print("\nRNA Sequence:", rna)

    # Step 12: Identify codons from RNA
    codons = []

    for i in range(0, len(rna), 3):
        codon = rna[i:i+3]

        if len(codon) == 3:
            codons.append(codon)

        else:
         print("Incomplete codon:", codon)

    print("Codons:", codons)

else:
    print("\nInvalid DNA Sequence!")
    print("Please enter only A, T, G and C.")

# Start codon identification

if "AUG" in codons:
    print("Start codon AUG found!")
else:
    print("No start codon found.")

# Stop codon identification

stop_codons = ["UAA", "UAG", "UGA"]

found_stop = False

for codon in codons:
    if codon in stop_codons:
        print("Stop codon found:", codon)
        found_stop = True

if not found_stop:
    print("No stop codon found.")
    