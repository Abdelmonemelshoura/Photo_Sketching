import cv2
import matplotlib.pyplot as plt

# 1. قراءة الصورة
input_img = cv2.imread('Couple.jpg')
# تحويل الألوان للتعامل الصحيح مع مكتبة العرض
input_rgb = cv2.cvtColor(input_img, cv2.COLOR_BGR2RGB)

# 2. العمليات الحسابية
grey_img = cv2.cvtColor(input_img, cv2.COLOR_BGR2GRAY)
invert_img = 255 - grey_img
blur_img = cv2.GaussianBlur(invert_img, (21, 21), 15)

def dodgeColour(image, mask):
    return cv2.divide(image, 255 - mask, scale=256)

pencil_sketch = dodgeColour(grey_img, blur_img)

# 3. إعداد العرض في شبكة واحدة (2x3)
plt.figure(figsize=(12, 8))

# عرض الصور
plt.subplot(2, 3, 1), plt.imshow(input_rgb), plt.title('Input image')
plt.subplot(2, 3, 2), plt.imshow(grey_img, cmap="gray"), plt.title('Greyscale')
plt.subplot(2, 3, 3), plt.imshow(invert_img, cmap="gray"), plt.title('Invert image')
plt.subplot(2, 3, 4), plt.imshow(blur_img, cmap="gray"), plt.title('Gaussian Blur')
plt.subplot(2, 3, 5), plt.imshow(pencil_sketch, cmap="gray"), plt.title('Pencil Sketch')

# إخفاء المحاور لتكون الصورة أنظف
for i in range(1, 6):
    plt.subplot(2, 3, i).axis('off')

plt.tight_layout()
plt.show()