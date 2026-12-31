import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from ucimlrepo import fetch_ucirepo

# fetch the dataset
diabetes= fetch_ucirepo(id=296)

# concatnate the dataset into a dataframe
df= pd.concat([diabetes.data.features, diabetes.data.targets], 
              axis=1
              )

# show the first 5 records
print(df.head())

print("_________________________________\n\nDataset Information")
print(df.info())
print("_________________________________\n\nDataset Summary")
print(df.info())
print("_________________________________\n\nDataset Shape")
print(df.shape)
