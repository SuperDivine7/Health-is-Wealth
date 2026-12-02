import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


# Connect to SQLite

def load_data():
    conn = sqlite3.connect('mylog.db')

    df = pd.read_sql("SELECT * FROM daily_stats", conn)

    # Convert date into days
    df["date"] = pd.to_datetime(df["date"])

    df["day"] = df["date"].dt.day_name()

    # Date converted to days as numbers and then seperated into columns
    df["date"].dt.dayofweek

    df["weekend"] = df["date"].dt.dayofweek >= 5

    # Seperate activity_mins into categories
    df["activity_level"] = pd.cut(
        df["activity_mins"],
        bins=[0, 30, 60, float("inf")],
        labels=["Low", "Moderate", "High"],
        right=False
    )

    conn.close()

    return df


# Scatter plot table function

def plot_scatter(df, col1, col2):
    data = df[[col1, col2]].dropna()

    plt.figure()
    plt.scatter(data[col1], data[col2])
    plt.xlabel(col1)
    plt.ylabel(col2)
    plt.title(f"Relationship Between {col1} and {col2}")
    plt.show()


# Grouped average function

def group_avg(df, group_col, value_col):
    result = df.groupby(group_col)[value_col].agg(["mean", "median", "std", "min", "max", "count"]).round(2)
    return result


# Correlation Function

def sp_corr(df, col1, col2, method="pearson"):
    result = df[col1].corr(df[col2], method=method)
    return round(result, 2)


if __name__ == "__main__":

    df = load_data()

    # Answering Questions: Question 1

    #print(group_avg(df, "mood", "calories"))

    #print(sp_corr(df, "mood", "calories"))
    #print(sp_corr(df, "mood", "activity_mins"))

    # Creating a bar chart for Question 1

    result = group_avg(df, "mood", "calories")

    plt.bar(result.index, result["mean"])

    plt.xlabel("Mood Rating")
    plt.ylabel("Average Caloric Intake (kcal)")
    plt.title("How Mood affects Average Caloric Intake")
    plt.xticks([1, 2, 3, 4, 5])

    #plt.show()

    # Question 2

    print(group_avg(df, "activity_level", "mood"))

    # Create Chart for Q2

    result = group_avg(df, "activity_level", "mood")

    plt.figure()
    plt.bar(result.index, result["mean"])
    plt.xlabel("Activity Level")
    plt.ylabel("Average Mood Rating")
    plt.title("Average Mood by Activity Level")
    plt.ylim(0, 5)
    plt.show()

    # Question 3

    print(sp_corr(df, "sleep_hrs", "weight", "pearson"))

    sleep_weight = df[["sleep_hrs", "weight"]].dropna()

    print(sleep_weight.count())

    # Create scatter plot for question 3

    plt.figure()
    plt.scatter(sleep_weight["sleep_hrs"], sleep_weight["weight"])

    plt.xlabel("Hours of Sleep")
    plt.ylabel("Weight (kg)")
    plt.title("Relationship Between Sleep Duration and Weight")

    plt.show()

    print(df.groupby("day")["screen_time"].mean().round(2))

    print(df.groupby("weekend")["screen_time"].mean().round(2))
