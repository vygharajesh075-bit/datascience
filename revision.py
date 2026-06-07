import numpy as np

print("========== NUMPY MASTER DEMO ==========\n")

# =========================
# 1. ARRAY CREATION
# =========================
print("1. ARRAY CREATION")

a = np.array([1, 2, 3, 4])
b = np.array([[1, 2], [3, 4]])

zeros = np.zeros((2,3))
ones = np.ones((2,3))
identity = np.eye(3)

arange = np.arange(0, 10, 2)
linspace = np.linspace(0, 1, 5)

print("Array:", a)
print("2D Array:\n", b)
print("Zeros:\n", zeros)
print("Ones:\n", ones)
print("Identity:\n", identity)
print("Arange:", arange)
print("Linspace:", linspace)


# =========================
# 2. ATTRIBUTES
# =========================
print("\n2. ARRAY ATTRIBUTES")

print("Shape:", b.shape)
print("Dimensions:", b.ndim)
print("Size:", b.size)
print("Data type:", b.dtype)


# =========================
# 3. INDEXING & SLICING
# =========================
print("\n3. INDEXING & SLICING")

arr = np.array([10, 20, 30, 40, 50])
print("Index 2:", arr[2])
print("Slice:", arr[1:4])

matrix = np.array([[1,2,3],[4,5,6]])
print("Element:", matrix[1,2])


# =========================
# 4. MATHEMATICAL OPERATIONS
# =========================
print("\n4. MATH OPERATIONS")

x = np.array([1,2,3])
y = np.array([4,5,6])

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Power:", x ** 2)


# =========================
# 5. STATISTICS
# =========================
print("\n5. STATISTICS")

data = np.array([1,2,3,4,5])

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Std Dev:", np.std(data))
print("Sum:", np.sum(data))
print("Min:", np.min(data))
print("Max:", np.max(data))


# =========================
# 6. RESHAPING
# =========================
print("\n6. RESHAPING")

arr = np.arange(6)
reshaped = arr.reshape(2,3)

print("Original:", arr)
print("Reshaped:\n", reshaped)


# =========================
# 7. STACKING
# =========================
print("\n7. STACKING")

a = np.array([1,2])
b = np.array([3,4])

print("Vertical Stack:\n", np.vstack((a,b)))
print("Horizontal Stack:", np.hstack((a,b)))


# =========================
# 8. RANDOM
# =========================
print("\n8. RANDOM")

print("Random:", np.random.rand(3))
print("Random Int:", np.random.randint(1, 10, 5))


# =========================
# 9. BOOLEAN MASKING
# =========================
print("\n9. BOOLEAN MASKING")

arr = np.array([10, 20, 30, 40])
print("Greater than 20:", arr[arr > 20])


# =========================
# 10. LINEAR ALGEBRA
# =========================
print("\n10. LINEAR ALGEBRA")

A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])

print("Matrix Multiply:\n", np.dot(A,B))
print("Determinant:", np.linalg.det(A))
print("Inverse:\n", np.linalg.inv(A))


# =========================
# 11. BROADCASTING
# =========================
print("\n11. BROADCASTING")

arr = np.array([1,2,3])
print("Add scalar:", arr + 10)


# =========================
# 12. FILE HANDLING
# =========================
print("\n12. FILE HANDLING")

np.save("array.npy", arr)
loaded = np.load("array.npy")

print("Saved and Loaded:", loaded)


print("\n========== END ==========")