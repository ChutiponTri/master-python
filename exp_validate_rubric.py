import pandas as pd
from sklearn.metrics import classification_report

df = pd.read_excel("written/validate_rubric.xlsx")

def report_refine():
    df_cpy = df[df["Edit"].isin([0, 1, 2, 3])].copy()
    print(df_cpy[["Score", "Edit"]])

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

def count_refine():
    df_cpy = df[df["Edit"].isin([0, 1, 2, 3])].copy()
    df_9th = df[df["Edit"] == 9].copy()
    # print(df_cpy[["Score", "Edit"]])

    chatgpt = df_cpy[df_cpy["Source"] == "chatgpt"].reset_index(drop=True)
    typhoon = df_cpy[df_cpy["Source"] == "typhoon"].reset_index(drop=True)
    gemini = df_cpy[df_cpy["Source"] == "gemini"].reset_index(drop=True)
    grok = df_cpy[df_cpy["Source"] == "grok"].reset_index(drop=True)
    claude = df_cpy[df_cpy["Source"] == "claude"].reset_index(drop=True)

    chatgpt9 = df_9th[df_9th["Source"] == "chatgpt"].reset_index(drop=True)
    typhoon9 = df_9th[df_9th["Source"] == "typhoon"].reset_index(drop=True)
    gemini9 = df_9th[df_9th["Source"] == "gemini"].reset_index(drop=True)
    grok9 = df_9th[df_9th["Source"] == "grok"].reset_index(drop=True)
    claude9 = df_9th[df_9th["Source"] == "claude"].reset_index(drop=True)

    chatgpt_count = (chatgpt["Score"] != chatgpt["Edit"]).sum()
    typhoon_count = (typhoon["Score"] != typhoon["Edit"]).sum()
    gemini_count = (gemini["Score"] != gemini["Edit"]).sum()
    grok_count = (grok["Score"] != grok["Edit"]).sum()
    claude_count = (claude["Score"] != claude["Edit"]).sum()

    print(f"ChatGPT Count: {chatgpt_count}")
    print(f"Typhoon Count: {typhoon_count}")
    print(f"Gemini Count: {gemini_count}")
    print(f"Grok Count: {grok_count}")
    print(f"Claude Count: {claude_count}", end="\n\n")

    chatgpt_count_9 = (chatgpt9["Score"] != chatgpt9["Edit"]).sum()
    typhoon_count_9 = (typhoon9["Score"] != typhoon9["Edit"]).sum()
    gemini_count_9 = (gemini9["Score"] != gemini9["Edit"]).sum()
    grok_count_9 = (grok9["Score"] != grok9["Edit"]).sum()
    claude_count_9 = (claude9["Score"] != claude9["Edit"]).sum()

    print(f"ChatGPT Reason Count: {chatgpt_count_9}")
    print(f"Typhoon Reason Count: {typhoon_count_9}")
    print(f"Gemini Reason Count: {gemini_count_9}")
    print(f"Grok Reason Count: {grok_count_9}")
    print(f"Claude Reason Count: {claude_count_9}", end="\n\n")

    overall_count = (df_cpy["Score"] != df_cpy["Edit"]).sum()
    overall_count_9 = (df_9th["Score"] != df_9th["Edit"]).sum()

    print(f"Overall Count: {overall_count}")
    print(f"Overall Reason Count: {overall_count_9}")


def check_llm_vs_type():
    df_cpy = df.copy()
    blooms = ["Remembering", "Understanding", "Applying", "Analyzing", "Evaluation", "Creating"]
    llms = ["chatgpt", "typhoon", "gemini", "grok", "claude"]

    for bloom in blooms:
        for llm in llms:
            values = df_cpy[
                (df_cpy["Source"] == llm) &
                (df_cpy["Type"].str.contains(bloom, case=False, na=False))
            ]
            total = len(values)
            score = (values["Edit"] == values["Score"]).sum()

            if total > 0:
                pct = score / total * 100
                print(f"{bloom} with {llm} got {score} / {total} -> {pct:.2f}%")
            else:
                print(f"{bloom} with {llm} -> No data")
    

if __name__ == '__main__':
    check_llm_vs_type()