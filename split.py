from pathlib import Path


def main() -> None:
	counter = 0
	cutoff_month = 3
	cutoff_day = 4

	data_path = Path(__file__).with_name("data.csv")

	with data_path.open("r", encoding="utf-8") as file:
		for raw_line in file:
			line = raw_line.strip()
			if not line:
				continue

			date_part = line.split()[0]
			month_str, day_str, _ = date_part.split("/")

			month = int(month_str)
			day = int(day_str)

			if month < cutoff_month or (month == cutoff_month and day <= cutoff_day):
				counter += 1

	print(counter)


if __name__ == "__main__":
	main()
