import pandas as pd
from qera.qpac import QPAC
from qera.fair_sched import FairScheduler
from qera.utils import load_data

def main():
    df = load_data("dataset/healthcare_data.csv")

    qpac = QPAC()
    fair_sched = FairScheduler()

    results = []
    for _, row in df.iterrows():
        alloc = qpac.allocate(row)
        results.append(alloc)

    alloc_df = pd.DataFrame(results)
    alloc_df.to_csv("dataset/allocations.csv", index=False)

    priorities, fairness = fair_sched.schedule(df)
    print("Sample priorities:", priorities[:5])
    print("Fairness Index:", fairness)

if __name__ == "__main__":
    main()
