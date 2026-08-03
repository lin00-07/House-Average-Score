import csv

houses = {}
with open("students.csv") as file:
    reader = csv.DictReader(file)

    for row in reader:
        house = row["house"]
        score = int(row["score"])

        if house not in houses:
            houses[house] = {
                "total" : 0,
                "count" : 0
            }
        
        houses[house]["total"] += score
        houses[house]["count"] += 1

for house in sorted(houses):
    average = (
        houses[house]["total"]
        /houses[house]["count"]
        )

    print(f"{house}: {average:.2f}")