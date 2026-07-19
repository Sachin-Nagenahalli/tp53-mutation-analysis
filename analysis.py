import pandas as pd

file_path = "data/raw/brca_tcga_pan_can_atlas_2018/data_mutations.txt"

df = pd.read_csv(file_path, sep="\t", low_memory=False)

tp53 = df[df["Hugo_Symbol"] == "TP53"]

# Unique patients in the dataset
total_patients = df["Tumor_Sample_Barcode"].nunique()

# Patients with TP53 mutation
tp53_patients = tp53["Tumor_Sample_Barcode"].nunique()

frequency = (tp53_patients / total_patients) * 100

print("Total Patients:", total_patients)
print("Patients with TP53 mutation:", tp53_patients)
print(f"TP53 Mutation Frequency: {frequency:.2f}%")

print("\nMutation Types:")
print(tp53["Variant_Classification"].value_counts())