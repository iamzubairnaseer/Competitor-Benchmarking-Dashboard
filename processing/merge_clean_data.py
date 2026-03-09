# import pandas as pd

# bs = pd.read_csv(r".\..\data\bs_raw-discount-3.csv")
# jj = pd.read_csv(r".\..\data\jj_raw.csv")

# # Add brand column
# bs["brand"] = "Bonanza Satrangi"
# jj["brand"] = "Junaid Jamshed"

# # Merge datasets
# benchmark = pd.concat([bs, jj], ignore_index=True)

# # Save result
# benchmark.to_csv(r".\..\data\competitor_benchmark.csv", index=False)

import pandas as pd

bs = pd.read_csv(r".\..\data\bs_raw-discount-3.csv")
jj = pd.read_csv(r".\..\data\jj_raw.csv")

# Insert brand as first column
bs.insert(0, "brand", "Bonanza Satrangi")
jj.insert(0, "brand", "Junaid Jamshed")

benchmark = pd.concat([bs, jj], ignore_index=True)

benchmark.to_csv(r".\..\data\competitor_benchmark.csv", index=False)
