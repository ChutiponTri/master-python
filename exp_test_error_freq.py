import pandas as pd

def cmp_test_llm_teacher(name: str, flag: str = False, excel: bool = False):
    if name not in ["nae", "poi"]:
        return "Please input correct name"
    
    df_llm = pd.read_excel("written/testset_llm.xlsx")
    df_nae = pd.read_excel(f"written/testset_{name}.xlsx")

    df_llm[f"{name}"] = df_nae["Score"]
    print(df_llm.columns)

    record = ["over-scoring" if df_llm["Score"][i] > df_llm[f"{name}"][i] else ("under-scoring" if df_llm["Score"][i] < df_llm[f"{name}"][i] else "Equal") for i in range(len(df_llm))]

    count = [i for i in record if i == "Equal"]

    print(f"Score = {len(count)} / {len(record)}")
    print(f"Percent {name} = {len(count) / len(record) * 100}")



    df_llm[f"Freq_{name}"] = record

    if not flag:
        if name == "nae":
            poi = cmp_test_llm_teacher("poi", True)
            df_llm = pd.concat([df_llm, poi], axis=1)
            if excel:
                df_llm.to_excel("written/nae_vs_llm.xlsx", index=False)
        elif name == "poi":
            nae = cmp_test_llm_teacher("nae", True)
            df_llm = pd.concat([df_llm, nae], axis=1)
            if excel:
                df_llm.to_excel("written/nae_vs_llm.xlsx", index=False)
    else:
        return df_llm[[name, f"Freq_{name}"]]


    # df_llm.to_excel("written/nae_vs_llm.xlsx", index=False)

def cmp_test_teacher_teacher(excel: bool = False):
    df_nae = pd.read_excel("written/testset_nae.xlsx")
    df_poi = pd.read_excel("written/testset_poi.xlsx")
    df_llm = df_nae[["Type",	"Instruction", "Question", "Rubric", "Answer"]]

    df_llm[f"nae"] = df_nae["Score"]
    df_llm[f"poi"] = df_poi["Score"]
    print(df_llm.columns)

    record = ["Nae" if df_llm["nae"][i] > df_llm["poi"][i] else ("Ploy" if df_llm["nae"][i] < df_llm["poi"][i] else "Equal") for i in range(len(df_llm))]

    count = [i for i in record if i == "Equal"]
    print(f"Score = {len(count)} / {len(record)}")

    df_llm["Freq"] = record
    df_llm["Source"] = df_nae["Source"]

    if excel: 
        df_llm.to_excel("written/nae_vs_poi.xlsx", index=False)


if __name__ == '__main__':
    cmp_test_teacher_teacher()
    # cmp_test_llm_teacher("nae")