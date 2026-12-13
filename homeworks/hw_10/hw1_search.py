import timeit
import matplotlib.pyplot as plt

N_values = [100, 1_000, 10_000, 100_000]
number = 1000
target = -1

times = {"list": [], "set": [], "dict": []}
for n in N_values:
    data = {
        "list": list(range(n)),
        "set": set(range(n)),
        "dict": {i: i for i in range(n)},
    }
    for name, coll in data.items():
        t = min(timeit.repeat("target in data", globals={"target": target, "data": coll},
                              number=number, repeat=5))
        times[name].append(t / number * 1_000_000)

print(f"{'n':>8} | {'list, мкс':>10} | {'set, мкс':>9} | {'dict, мкс':>9} | {'set быстрее':>11} | {'dict быстрее':>12}")
print("-" * 74)
for i, n in enumerate(N_values):
    tl, ts, td = times["list"][i], times["set"][i], times["dict"][i]
    print(f"{n:>8} | {tl:>10.4f} | {ts:>9.4f} | {td:>9.4f} | {tl / ts:>10.0f}× | {tl / td:>11.0f}×")

t0 = min(timeit.repeat("0 in data", globals={"data": list(range(100_000))}, number=number, repeat=5))
print(f"\nпоиск 0 (первый элемент) в list при n = 100000: {t0 / number * 1e6:.4f} мкс")

fig, ax = plt.subplots(figsize=(8, 5))
for name, style in [("list", "o-"), ("set", "s-"), ("dict", "^--")]:
    ax.plot(N_values, times[name], style, label=name)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("n (размер коллекции)")
ax.set_ylabel("время одной проверки, мкс")
ax.set_title("Поиск элемента: list vs set vs dict")
ax.grid(True, which="both", alpha=0.2)
ax.legend()
plt.savefig("hw1_search.png", dpi=150, bbox_inches="tight")
plt.show()

print("\nВывод: list — O(n), время растёт пропорционально n; set и dict — O(1), "
      "время почти не зависит от n. set и dict почти одинаковы: set устроен как dict без значений.")
