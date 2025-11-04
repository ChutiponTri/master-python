import pandas as pd

df_nae = pd.read_excel("written/testset_nae.xlsx")
df_poi = pd.read_excel("written/testset_poi.xlsx")
df_non = pd.read_excel("written/testset_nae_no_rubric.xlsx")
df_llm = pd.read_excel("written/testset_llm.xlsx")

def compare():
    score_nae = df_nae["Score"].copy()
    score_poi = df_poi["Score"].copy()

    comp = (score_nae == score_poi).sum()

    # print(score_nae)
    # print(score_poi)
    print(f"Compare Rubric score = {comp}")

    test_poi = df_poi[score_nae != score_poi]
    # print(test_poi["Score"])

    test_nae = df_nae[score_nae != score_poi]
    # print(test_nae["Score"])


    for i in [0, 1, 2, 3]:
        item = (test_poi["Score"] == i).sum()
        print(f"From Tippanan vs Nadbuan -> Score = {i} got: {item}")
    for i in [0, 1, 2, 3]:
        item = (test_nae["Score"] == i).sum()
        print(f"From Nadbuan vs Tippanan -> Score = {i} got: {item}")


def non_rubric():
    score_nae = df_nae["Score"].copy()
    score_poi = df_poi["Score"].copy()
    no_rubric = df_non["Score"].copy()
    comp_nae = (no_rubric == score_nae).sum()
    comp_poi = (no_rubric == score_poi).sum()
    print(f"Compare Nadbuan vs Non-Rubric score = {comp_nae}")
    print(f"Compare Tippanan vs Non-Rubric score = {comp_poi}")

    from_nae_r = score_nae[score_nae != no_rubric]
    from_r_nae = no_rubric[score_nae != no_rubric]
    from_poi_r = score_poi[score_poi != no_rubric]
    from_r_poi = no_rubric[score_poi != no_rubric]

    for i in [0, 1, 2, 3]:
        item = (from_nae_r == i).sum()
        print(f"From Nadbuan vs Non-R -> Score = {i} got: {item}")
    for i in [0, 1, 2, 3]:
        item = (from_r_nae == i).sum()
        print(f"From Non-R vs Nadbuan -> Score = {i} got: {item}")
    for i in [0, 1, 2, 3]:
        item = (from_poi_r == i).sum()
        print(f"From Tippanan vs Non-R -> Score = {i} got: {item}")
    for i in [0, 1, 2, 3]:
        item = (from_r_poi == i).sum()
        print(f"From Non-R vs Tippanan -> Score = {i} got: {item}")

def poi_vs_llm():
    score_llm = df_llm["Score"].copy()
    score_poi = df_poi["Score"].copy()

    comp = (score_llm == score_poi).sum()

    # print(score_llm)
    # print(score_poi)
    print(f"Tippanan = LLM -> {comp} / {len(score_poi)}")

    test_poi = df_poi[score_llm != score_poi]
    # print(test_poi["Score"])

    test_llm = df_llm[score_llm != score_poi]
    # print(test_llm["Score"])

    for i in [0, 1, 2, 3]:
        item = (test_poi["Score"] == i).sum()
        print(f"From Tippanan vs LLM -> Score = {i} got: {item}")
    for i in [0, 1, 2, 3]:
        item = (test_llm["Score"] == i).sum()
        print(f"From LLM vs Tippanan -> Score = {i} got: {item}")

def nae_vs_llm():
    score_llm = df_llm["Score"].copy()
    score_nae = df_nae["Score"].copy()

    comp = (score_llm == score_nae).sum()

    # print(score_llm)
    # print(score_nae)
    print(f"Nabduan = LLM -> {comp} / {len(score_nae)}")

    test_nae = df_nae[score_llm != score_nae]
    # print(test_nae["Score"])

    test_llm = df_llm[score_llm != score_nae]
    # print(test_llm["Score"])

    for i in [0, 1, 2, 3]:
        item = (test_nae["Score"] == i).sum()
        print(f"From Nabduan vs LLM -> Score = {i} got: {item}")
    for i in [0, 1, 2, 3]:
        item = (test_llm["Score"] == i).sum()
        print(f"From LLM vs Nabduan -> Score = {i} got: {item}")

def avg_vs_llm():
    avg_score = (df_poi["Score"] + df_nae["Score"]) / 2
    score_llm = df_llm["Score"]

    # Count exact matches (only when avg is exactly same as LLM score)
    comp = (score_llm == avg_score).sum()
    print(f"Average(Humans) = LLM -> {comp} / {len(avg_score)}")

    # Show mismatches
    test_avg = avg_score[score_llm != avg_score]
    test_llm = score_llm[score_llm != avg_score]

    for i in [0, 1, 2, 3]:
        print(f"From Avg(Humans) vs LLM -> Score = {i} got: {(test_avg == i).sum()}")
    for i in [0, 1, 2, 3]:
        print(f"From LLM vs Avg(Humans) -> Score = {i} got: {(test_llm == i).sum()}")
    
if __name__ == '__main__':
    avg_vs_llm()