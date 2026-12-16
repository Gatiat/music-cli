import timeit 

from fixed_closure_5 import TRACKS, create_genre_filter

# Измеряем время выполнения фильтра 
time = timeit.timeit(stmt=lambda: create_genre_filter("rock")(TRACKS), number=1000) 

print(f"Время 1000 вызовов genre_filter: {time:.4f} сек")