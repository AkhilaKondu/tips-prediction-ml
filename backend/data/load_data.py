import pandas as pd # to create dataframes
import seaborn as sns # to load datasets
#write a function to load the dataset from seaborn
#and return as a pandas dataframe
def load_data():
    """load the tips dataset from seaborn and
    return as a pandas dataframe"""
    df = sns.load_dataset('tips')
    return df
