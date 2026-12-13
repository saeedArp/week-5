event_a = {"101", "102", "103", "104", "105"}
event_b = {"103", "104", "105", "106", "107"}

print("Event A:", event_a)
print("Event B:", event_b)

common = event_a & event_b
print("\nCommon (A & B):", common)

all_people = event_a | event_b
print("All people (A | B):", all_people)

only_a = event_a - event_b
print("Only in A (A - B):", only_a)

only_b = event_b - event_a
print("Only in B (B - A):", only_b)


