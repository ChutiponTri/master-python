import pandas as pd

df = pd.read_excel("written/testset_llm.xlsx")

def count_type():
    bloom = ["Remembering", "Understanding", "Applying", "Analyzing", "Evaluation", "Creating"]
    llms = ["gemini", "claude", "algorithm"]
    for i in bloom:
        count = 0
        for j in df["Type"]:
            if i in j:
                count += 1
        print(f"Type {i} contains: {count} questions")
    print()
    for i in llms:
        length = len(df[df["Source"] == i])
        print(f"{i.capitalize()} got {length} questions")

if __name__ == '__main__':
    count_type()