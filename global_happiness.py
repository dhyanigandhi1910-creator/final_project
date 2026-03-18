import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def main():

    print("\nDataset Menu:")
    print("1 Default Dataset")
    print("2 Use Your Own Dataset")

    choice = int(input("\nEnter your choice: "))

    match choice:
        case 1:
            df = pd.read_csv("C:/Users/ASUS/OneDrive/Desktop/.vscode/global_hapiness_data.csv")
        case 2:
            path = input("Enter your dataset CSV path: ")
            df = pd.read_csv(path)
        case _:
            print("Invalid choice")
            exit()

    # First 5 rows
    print("\nFirst 5 rows of dataset:")
    print(df.head())

    # Last 5 rows
    print("\nLast 5 rows of dataset:")
    print(df.tail())

    # Dataset info
    print("\nDataset info:")
    print(df.info())

    # Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    while True:

        print("\nVisualization menu:")
        print("1 Happiness Score by Top Countries")
        print("2 GDP vs Happiness Score")
        print("3 Correlation Heatmap")
        print("4 Happiness Score Distribution")
        print("5 Region Wise Happiness")
        print("6 Exit")

        choice = int(input("\nEnter your choice: "))

        match choice:

            case 1:
                fig = plt.figure(figsize=(14,6))

                top = df.sort_values("Happiness Score", ascending=False).head(10)

                plt.bar(top['Country'], top['Happiness Score'],
                        color="royalblue", edgecolor="black")

                plt.title("Top 10 Happiest Countries")
                plt.xlabel("Country")
                plt.ylabel("Happiness Score")
                plt.xticks(rotation=45)

                plt.grid(axis="y", linestyle="--", alpha=0.6)
                plt.tight_layout()
                plt.show()

                save=input("Save graph? (yes/no): ")

                match save.lower():
                    case "yes":
                        name=input("Enter file name: ")
                        fig.savefig(name+".png")
                    case "no":
                        pass
                    case _:
                        print("Invalid option")

            case 2:
                fig = plt.figure(figsize=(12,6))

                plt.scatter(df['Economy (GDP per Capita)'],
                            df['Happiness Score'],
                            color="green")

                plt.title("GDP vs Happiness Score")
                plt.xlabel("GDP per Capita")
                plt.ylabel("Happiness Score")

                plt.grid(True, linestyle="--", alpha=0.6)
                plt.tight_layout()
                plt.show()

                save=input("Save graph? (yes/no): ")

                match save.lower():
                    case "yes":
                        name=input("Enter file name: ")
                        fig.savefig(name+".png")
                    case "no":
                        pass
                    case _:
                        print("Invalid option")

            case 3:
                fig = plt.figure(figsize=(10,7))

                sns.heatmap(df.corr(numeric_only=True),
                            annot=True,
                            cmap="coolwarm",
                            linewidths=0.5)

                plt.title("Happiness Dataset Correlation Heatmap")

                plt.tight_layout()
                plt.show()

                save=input("Save graph? (yes/no): ")

                match save.lower():
                    case "yes":
                        name=input("Enter file name: ")
                        fig.savefig(name+".png")
                    case "no":
                        pass
                    case _:
                        print("Invalid option")

            case 4:
                fig = plt.figure(figsize=(12,6))

                plt.hist(df['Happiness Score'],
                         bins=30,
                         color="teal",
                         edgecolor="black")

                plt.title("Happiness Score Distribution")
                plt.xlabel("Score")
                plt.ylabel("Frequency")

                plt.grid(True, linestyle="--", alpha=0.6)
                plt.tight_layout()
                plt.show()

                save=input("Save graph? (yes/no): ")

                match save.lower():
                    case "yes":
                        name=input("Enter file name: ")
                        fig.savefig(name+".png")
                    case "no":
                        pass
                    case _:
                        print("Invalid option")

            case 5:
                fig = plt.figure(figsize=(14,6))

                sns.boxplot(x="Region",
                            y="Happiness Score",
                            data=df)

                plt.title("Region Wise Happiness Score")
                plt.xticks(rotation=45)

                plt.grid(True, linestyle="--", alpha=0.6)
                plt.tight_layout()
                plt.show()

                save=input("Save graph? (yes/no): ")

                match save.lower():
                    case "yes":
                        name=input("Enter file name: ")
                        fig.savefig(name+".png")
                    case "no":
                        pass
                    case _:
                        print("Invalid option")

            case 6:
                print("Analysis Completed")
                break

            case _:
                print("Invalid Choice")


if __name__ == "__main__":
    main()