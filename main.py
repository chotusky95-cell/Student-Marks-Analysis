import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Final_Marks_Data.csv")

print("Student Marks Data:")
print(df)

subjects = df.columns[1:] 

print("\nSubject-wise Analysis:")
for subject in subjects:
    print(f"\n{subject}")
    print("Average:", df[subject].mean())
    print("Maximum:", df[subject].max())
    print("Minimum:", df[subject].min())

df.set_index(df.columns[0])[subjects].plot(kind='bar', figsize=(10,6))
plt.title("Student Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend(title="Subjects")
plt.tight_layout()
plt.show()

