import pandas as pd


def clean_data(input_file, output_file):

    df = pd.read_csv(input_file)

    print("Original Records:", len(df))

    df = df.drop_duplicates()

    df = df[
        df["Email"] != "Not Available"
    ]

    df = df[
        df["Phone"] != "Not Available"
    ]

    df = df.sort_values(
        by="Business Name"
    )

    df = df.reset_index(drop=True)

    print("Clean Records:", len(df))

    df.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig"
    )

    return df