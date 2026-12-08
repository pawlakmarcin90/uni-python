import matplotlib.pyplot as plt

labels = ["A", "B", "C", "D", "E", "F"]
size = [5, 13, 15, 26, 77, 90]
size_a = [6, 13, 17, 33, 77, 86]
expected = [10, 15, 20, 40, 80, 100]


plt.xlabel("name")
plt.ylabel("values")
plt.title("Test GRAPH")

plt.plot(labels, size_a, "ro-")
plt.plot(labels, size, "go--")
plt.bar(labels, expected)
plt.show()