import pandas as pd
def load_csv(path):
    df = pd.read_csv(path)
    return df

def add_expense(expense:list[int]):
    sum=0
    for i in expense:
        sum+=i
    return sum
        