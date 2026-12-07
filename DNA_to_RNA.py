# This program will transcribe DNA to RNA

# input DNA sequence or you could write your sequence
dna_string = "GATGGAACTTGACTACGTAAATT"

rna_string = dna_string.replace("T", "U")

# output the side by side comparison.
print(f"DNA: {dna_string}")
print(f"RNA: {rna_string}")
