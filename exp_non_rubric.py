import pandas as pd
from pythainlp import word_tokenize
from sklearn.metrics import classification_report

df = pd.read_excel("written/written_without_rubric.xlsx")

def report():
    df_cpy = df.iloc[:340, :]
    # print(df_cpy)

    chatgpt = df_cpy[df_cpy["Source"] == "chatgpt"].reset_index(drop=True)
    typhoon = df_cpy[df_cpy["Source"] == "typhoon"].reset_index(drop=True)
    gemini = df_cpy[df_cpy["Source"] == "gemini"].reset_index(drop=True)
    grok = df_cpy[df_cpy["Source"] == "grok"].reset_index(drop=True)
    claude = df_cpy[df_cpy["Source"] == "claude"].reset_index(drop=True)
    # print(chatgpt)

    chatgpt_report = classification_report(chatgpt["Edit"], chatgpt["Score"])
    print("Chatgpt")
    print(chatgpt_report)
    print()

    typhoon_report = classification_report(typhoon["Edit"], typhoon["Score"])
    print("Typhoon")
    print(typhoon_report)
    print()

    gemini_report = classification_report(gemini["Edit"], gemini["Score"])
    print("Gemini")
    print(gemini_report)
    print()

    grok_report = classification_report(grok["Edit"], grok["Score"])
    print("Grok")
    print(grok_report)
    print()

    claude_report = classification_report(claude["Edit"], claude["Score"])
    print("Claude")
    print(claude_report)
    print()

    overall_report = classification_report(df_cpy["Edit"], df_cpy["Score"])
    print("Overall")
    print(overall_report)

def count_token():
    df["token"] = [len(word_tokenize(i)) for i in df["Answer"]]
    # print(df["token"].head())

    score_3 = df[df["Score"] == 3]
    score_2 = df[df["Score"] == 2]
    score_1 = df[df["Score"] == 1]
    score_0 = df[df["Score"] == 0]

    print("Non-Rubric Set")

    print(f"""Mean of 3 = {score_3["token"].mean()}""")
    print(f"""Mean of 2 = {score_2["token"].mean()}""")
    print(f"""Mean of 1 = {score_1["token"].mean()}""")
    print(f"""Mean of 0 = {score_0["token"].mean()}""")

    print(f"""Max of 3 = {score_3["token"].max()}""")
    print(f"""Max of 2 = {score_2["token"].max()}""")
    print(f"""Max of 1 = {score_1["token"].max()}""")
    print(f"""Max of 0 = {score_0["token"].max()}""")

    print(f"""Min of 3 = {score_3["token"].min()}""")
    print(f"""Min of 2 = {score_2["token"].min()}""")
    print(f"""Min of 1 = {score_1["token"].min()}""")
    print(f"""Min of 0 = {score_0["token"].min()}""")

if __name__ == '__main__':
    count_token()