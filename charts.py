import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

required_columns =["id","name","department","salary","city"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"missing columns:{column}")

df["id"] = pd.to_numeric(df["id"],errors="raise")
df["salary"]=pd.to_numeric(df["salary"],errors="raise")

print("employee data:")
print(df.columns)

# BAR CHART

average_salary = df.groupby("department")["salary"].mean()
plt.figure(figsize=(8,5))

bars=plt.bar(average_salary.index,average_salary.values,
             color="skyblue",edgecolor="black")
plt.title("average salary by department")
plt.xlabel("department")
plt.ylabel("average salary")

#disply salary value above each bar

plt.bar_label(bars,fmt="%.0f",padding=3)

plt.savefig("bar_chart.png",dpi=300)

plt.close()

print("\nBar chart create successfully!")

#HISTOGRAM

plt.figure(figsize=(8,5))

plt.hist(df["salary"],bins=5,color="orange",edgecolor="black")

plt.title("salary distribution")
plt.xlabel("salary")
plt.ylabel("number of employees")

plt.tight_layout()

plt.savefig("histogram.png",dpi=300)
plt.close
print("histogram created successfully")

plt.figure(figsize=(8,5))


#diff color

for department,group in df.groupby("department"):
    plt.scatter(group["id"],group["salary"],label=department,s=80)
    plt.title("employee id vs salary")
plt.xlabel("employee_id")
plt.ylabel("salary")

#dep legent

plt.legend(title = "department")
plt.grid(True,alpha=0.3)
plt.tight_layout()

plt.savefig("scatter_plot.png",dpi=300)
plt.close()
print("scatter plot created succesfully!")


#line chart

months=["jan","feb","mar","apr","may","jun"]
sales=[12,15,14,18,22,25]

plt.figure(figsize=(8,5))

plt.plot(months,sales,marker="o",color="green",
         linewidth=2,markersize=8,label="monthly sales")

plt.title("monthly sales")
plt.xlabel("months")
plt.ylabel("sales")

plt.legend()
plt.grid(True,alpha=0.3)
plt.tight_layout()


plt.savefig("line_chart.png",dpi=300)
plt.close()
print("line chart created successfully")

