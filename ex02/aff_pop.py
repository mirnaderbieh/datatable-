from matplotlib import pyplot as pl
from load_csv import load


def to_number(value):
    """Convert '29M', '300k' or '3.75M' into a real number."""
    if value.endswith("M"):
        return float(value[:-1]) * 1000000
    if value.endswith("k"):
        return float(value[:-1]) * 1000
    return float(value)


def main():
    try:
        file = load("population_total.csv")
        if file is None:
            return None
        years = list(range(1800, 2051))
        cols = [str(year) for year in years]

        leb_row = file[file["country"] == "Lebanon"]
        fr_row = file[file["country"] == "France"]

        leb = leb_row[cols].iloc[0].apply(to_number)
        fr = fr_row[cols].iloc[0].apply(to_number)

        pl.plot(years, leb, label="Lebanon")
        pl.plot(years, fr, label="France")

        pl.title("Population Projections")
        pl.xlabel("Year")
        pl.ylabel("population")
        pl.xticks(range(1800, 2052, 40))
        pl.yticks([20000000, 40000000, 60000000], ["20M", "40M", "60M"])
        pl.legend(loc="lower right")
        pl.show()
    except (ValueError, TypeError, KeyError) as e:
        print(f"Data error: {e}")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
