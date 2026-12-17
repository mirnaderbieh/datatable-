from matplotlib import pyplot as pl
from load_csv import load


def main():
    try:
        file = load("life_expectancy_years.csv")
        if file is None:
            return
        lebanon = file[file["country"] == "Lebanon"]
        lebanon = lebanon.drop(columns=["country"])
        years = lebanon.columns.astype(int)
        vals = lebanon.values.flatten()
        pl.plot(years, vals)
        pl.title("Lebanon Life expectancy Projections")
        pl.xlabel("Year")
        pl.ylabel("Life expectancy")
        pl.legend()
        pl.show()
    except (ValueError, TypeError, KeyError) as e:
        print(f"Data error: {e}")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
