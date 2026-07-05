import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Age": [18,19,20,21,22,23,24,25]
}

df = pd.DataFrame(data)

plt.hist(df["Age"], bins=5)

plt.xlabel("Age")
plt.ylabel("Frequency")
plt.title("Age Distribution")

plt.show()