import pandas as pd

### Royal Thai Institute Dataset
def read_royin():
    df = pd.read_excel("excel/testset_V5.xlsx")
    df = df.drop_duplicates("question").reset_index(drop=True)
    df.to_excel("excel/temp.xlsx", index=False)
    print(df)

### Training Set 
def read_training():
    df = pd.read_excel("written/collection_with_rubric.xlsx")
    df = df.drop_duplicates(["Instruction", "Question"]).reset_index(drop=True)
    bloom = ["Remembering", "Understanding", "Applying", "Analyzing", "Evaluation", "Creating"]

    for i in bloom:
        count = 0
        for j in df["Type"]:
            if i in j:
                count += 1
        print(f"Type {i} contains: {count} questions")

    print(bloom)

### Test Set 
def read_test():
    df = pd.read_excel("written/testset.xlsx")
    df = df.drop_duplicates(["Instruction", "Question"]).reset_index(drop=True)
    bloom = ["Remembering", "Understanding", "Applying", "Analyzing", "Evaluation", "Creating"]

    for i in bloom:
        count = 0
        for j in df["Type"]:
            if i in j:
                count += 1
        print(f"Type {i} contains: {count} questions")

    print(bloom)

if __name__ == '__main__':
    read_test()