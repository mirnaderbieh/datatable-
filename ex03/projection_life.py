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
        gdp = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
        life = load("life_expectancy_years.csv")
        if gdp is None or life is None:
            return None

        gdp_1900 = gdp[["country", "1900"]]
        life_1900 = life[["country", "1900"]]
        data = gdp_1900.merge(
            life_1900, on="country", suffixes=("_gdp", "_life")
        )

        data = data.dropna()

        pl.scatter(data["1900_gdp"], data["1900_life"])
        pl.title("1900")
        pl.xlabel("Gross domestic product")
        pl.ylabel("Life Expectancy")
        pl.xscale("log")
        pl.xticks([300, 1000, 10000], ["300", "1k", "10k"])
        pl.show()
    except (ValueError, TypeError, KeyError) as e:
        print(f"Data error: {e}")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
