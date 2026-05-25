import pandas as pd


def generate_report(csv_file, output_txt):
    # Read CSV into Dataframe
    df = pd.read_csv(csv_file)
    # Get statistical summary as string
    summary = df.describe().to_string()
    #  Open output file
    with open(output_txt,"w") as f:
        # write summary
        f.write(summary)

if __name__ == "__main__":
    generate_report("customers.csv","report.txt")