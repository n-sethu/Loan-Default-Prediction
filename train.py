import numpy as np
import pandas as pd
import matplotlib as plt

df = pd.read_csv("/Users/nikhilsethu1/Coding/Certifications/LoanDefaultPrediction/Loan_default.csv")
print(df.describe())
print(df.shape)
# [8 rows x 10 columns]
# (255347, 18)
