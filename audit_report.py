import pandas as pd

# CSV / Supabase export se records load karna
df = pd.read_csv("records.csv")

# 48 ghante se zyada pending records ko filter karna
delayed = df[(df["Status"] == "Pending") & (df["Hours_Elapsed"] > 48)]

# Flagged records ko automated n8n/email reporting ke liye save karna
delayed.to_csv("flagged_delayed_records.csv", index=False)

print(f"Total Records Checked: {len(df)}")
print(f"Delayed Records Flagged (>48 hrs): {len(delayed)}")
print(delayed[["Record_ID", "Client_Name", "Hours_Elapsed"]])
