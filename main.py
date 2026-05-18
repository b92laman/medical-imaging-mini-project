from src.utils import load_image, normalize, analyze_image
import matplotlib.pyplot as plt

# -----------------------------
# CONFIGURACIÓN DATASET
# -----------------------------
image_paths = [
    "./data/sample_1.png",
    "./data/sample_2.jpg",
    "./data/sample_3.png"
]

# -----------------------------
# 1. ANÁLISIS DEL DATASET
# -----------------------------
print("\n=== DATASET ANALYSIS ===")

for i, path in enumerate(image_paths):
    img = load_image(path)

    print(f"\nImage {i+1}: {path}")
    print(analyze_image(img))

# -----------------------------
# 2. VISUALIZACIÓN COMPARATIVA
# -----------------------------
fig, ax = plt.subplots(1, 3, figsize=(12,4))

for i, path in enumerate(image_paths):
    img = load_image(path)

    ax[i].imshow(img, cmap="gray")
    ax[i].set_title(f"Sample {i+1}")
    ax[i].axis("off")

plt.suptitle("Medical Imaging Dataset")
plt.tight_layout()
plt.show()

# -----------------------------
# 3. EJEMPLO DE NORMALIZACIÓN
# -----------------------------
img = load_image("./data/sample_1.png")
img_norm = normalize(img)

print("\n=== NORMALIZATION EXAMPLE ===")
print("Original:", analyze_image(img))
print("Normalized:", analyze_image(img_norm))

# -----------------------------
# 4. VISUALIZACIÓN ORIGINAL VS NORMALIZADA
# -----------------------------
plt.figure(figsize=(8,4))

plt.subplot(1,2,1)
plt.imshow(img, cmap="gray")
plt.title("Original")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(img_norm, cmap="gray")
plt.title("Normalized")
plt.axis("off")

plt.suptitle("Intensity Normalization")
plt.tight_layout()
plt.show()

# -----------------------------
# 5. HISTOGRAMA DE INTENSIDADES
# -----------------------------
plt.figure(figsize=(6,4))
plt.hist(img.ravel(), bins=50)
plt.title("Intensity Distribution (Sample 1)")
plt.xlabel("Pixel intensity")
plt.ylabel("Frequency")
plt.show()

# -----------------------------
# FIN
# -----------------------------
print("\nProject executed successfully ✔")