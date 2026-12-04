# In ski jumping competitions, each competitor is assessed by five judges.
# The highest and lowest scores are discarded. The remaining three scores
# are added up. Calculate and display the total points obtained by competitors.
# Use map(), sum(), min() and max().

# Oceny czterech zawodników od pięciu sędziów.
ratings = [
    (17, 15, 16, 17, 15),
    (16, 18, 19, 17, 19),
    (19, 15, 15, 19, 18),
    (18, 17, 19, 15, 16)
]

# Dla każdego zawodnika odejmujemy najwyższą i najniższą ocenę od sumy.
# Pozostałe trzy oceny tworzą wynik końcowy.
total_points = list(map(lambda scores: sum(scores) - max(scores) - min(scores), ratings))

print(total_points)
