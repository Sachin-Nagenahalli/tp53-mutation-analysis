import pandas as pd

df = pd.read_csv(
    "data/raw/brca_tcga_pan_can_atlas_2018/data_mutations.txt",
    sep="\t",
    low_memory=False
)

print(df.head())
print(df.columns)
print(df.shape)