import timeit
import tracemalloc
import matplotlib.pyplot as plt

N_values = [50_000, 200_000, 800_000]
methods = {
    "цикл + append": "out = []\nfor i in range(N):\n    out.append(i*i)",
    "list comprehension": "out = [i*i for i in range(N)]",
    "map + lambda": "out = list(map(lambda i: i*i, range(N)))",
}

times = {name: [] for name in methods}
memory = {name: [] for name in methods}
for N in N_values:
    for name, stmt in methods.items():
        t = min(timeit.repeat(stmt, globals={"N": N}, number=1, repeat=5))
        times[name].append(t * 1000)

        tracemalloc.start()
        exec(stmt, {"N": N})
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        memory[name].append(peak / (1024 * 1024))

print(f"{'способ':<20} | {'N':>7} | {'время, мс':>9} | {'память, МБ':>10}")
print("-" * 56)
for name in methods:
    for i, N in enumerate(N_values):
        print(f"{name:<20} | {N:>7} | {times[name][i]:>9.2f} | {memory[name][i]:>10.2f}")

tracemalloc.start()
exec("gen = (i*i for i in range(N))", {"N": 800_000})
print(f"\nгенератор, N = 800000: пиковая память {tracemalloc.get_traced_memory()[1]} байт")
tracemalloc.stop()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
for name in methods:
    ax1.plot(N_values, times[name], "o-", label=name)
ax1.set_xlabel("N")
ax1.set_ylabel("время, мс")
ax1.set_title("Время создания списка")
ax1.grid(True, alpha=0.3)
ax1.legend()

x = range(len(N_values))
width = 0.25
for i, name in enumerate(methods):
    ax2.bar([p + (i - 1) * width for p in x], memory[name], width, label=name)
ax2.set_xticks(list(x))
ax2.set_xticklabels([f"N={N}" for N in N_values])
ax2.set_ylabel("пиковая память, МБ")
ax2.set_title("Пиковая память")
ax2.grid(True, axis="y", alpha=0.3)
ax2.legend()

plt.savefig("hw2_squares.png", dpi=150, bbox_inches="tight")
plt.show()

print("\nВыводы:")
print("а) по памяти все способы равны: результат один и тот же список из N int;")
print("б) list comprehension быстрее всех: нет N вызовов метода append;")
print("в) map + lambda медленнее comprehension: на каждый элемент вызывается функция lambda.")
