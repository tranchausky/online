from datasets import load_dataset, concatenate_datasets
import pandas as pd

#dataset = load_dataset("danganhdat/vmlu-v1-5")
dataset = load_dataset("danganhdat/high-school-exams-vi")

# Gộp toàn bộ các split
all_data = concatenate_datasets([
    dataset[split_name]
    for split_name in dataset.keys()
])

print("Tổng số câu:", len(all_data))

df = all_data.to_pandas()

print(dataset["train"][0])

# Dataset có câu 4 hoặc 5 lựa chọn nên tạo đủ A-E
def get_choice(choices, index):
    if choices is None:
        return ""

    choices = list(choices)

    return choices[index] if len(choices) > index else ""

df["choice_a"] = df["choices"].apply(lambda x: get_choice(x, 0))
df["choice_b"] = df["choices"].apply(lambda x: get_choice(x, 1))
df["choice_c"] = df["choices"].apply(lambda x: get_choice(x, 2))
df["choice_d"] = df["choices"].apply(lambda x: get_choice(x, 3))
df["choice_e"] = df["choices"].apply(lambda x: get_choice(x, 4))

df = df[
    [
        "id",
        "subject",
        "question",
        "choice_a",
        "choice_b",
        "choice_c",
        "choice_d",
        "choice_e",
        "answer_key",
        "answer",
    ]
]

df.to_csv(
    "high-school-exams_all.csv",
    index=False,
    encoding="utf-8-sig"
)

print(f"Đã xuất {len(df)} câu hỏi ra high-school-exams.csv")