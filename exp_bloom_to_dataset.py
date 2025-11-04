import pandas as pd

def rubric():
    df_collection = pd.read_excel("written/collection_with_rubric.xlsx")
    df_written = pd.read_excel("written/written_with_rubric.xlsx")

    print("Before merge:", len(df_written), len(df_collection))

    df_collection_unique = df_collection.drop_duplicates(subset=["Instruction", "Question"])

    df_written = df_written.merge(
        df_collection_unique[["Instruction", "Question", "Type"]],
        on=["Instruction", "Question"],
        how="left"
    )

    print("After merge:", len(df_written))

    df_written.to_excel("written/written_with_rubric_t.xlsx", index=False)

def non_rubric():
    df_collection = pd.read_excel("written/collection_with_rubric.xlsx")
    df_written = pd.read_excel("written/written_without_rubric.xlsx")

    df_collection_unique = df_collection.drop_duplicates(subset=["Instruction", "Question"])

    df_written = df_written.merge(
        df_collection_unique[["Instruction", "Question", "Type"]],
        on=["Instruction", "Question"],
        how="left"
    )
    print(df_written)

    df_written.to_excel("written/written_without_rubric_t.xlsx", index=False)

def rubric_check():
    df = pd.read_excel("written/validate_rubric.xlsx")
    missing = df[df["Type"].isna()]
    print(missing)
    print(len(missing))

if __name__ == '__main__':
    rubric_check()
