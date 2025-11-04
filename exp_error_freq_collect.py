import pandas as pd

def collect_freq(excel: bool = False):
    df = pd.read_excel("written/validate_rubric.xlsx")

    record = ["over-scoring" if df["Score"][i] > df["Edit"][i] else ("under-scoring" if df["Score"][i] < df["Edit"][i] else "Equal") for i in range(len(df))]
    
    count = [i for i in record if i != "Equal"]
    
    print(f"Score = {len(count)} / {len(record)}")
    print(f"Percent = {len(count) / len(record) * 100}%")

    df["Error"] = record

    # print(df.head())
    # print(df.columns)

    if excel:
        df_error = df[df["Error"] != "Equal"].reset_index(drop=True)
        df_error.to_excel("written/nae_error_freq.xlsx", index=False)
        
if __name__ == '__main__':
    collect_freq(True)