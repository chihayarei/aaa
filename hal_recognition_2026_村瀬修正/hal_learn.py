import tensorflow as tf
import os, glob
import cv2

import numpy as np
import matplotlib.pyplot as plt
import random



images = []
labels = []


#画像読み込み
files = glob.glob('hal_train/oh/*.jpg')
for i, file in enumerate(files):
  img = cv2.imread(file)
  img = cv2.resize(img,(64,64))
  data = np.asarray(img)
  images.append(data)
  labels.append(0)


#画像読み込み
files = glob.glob('hal_train/nh/*.jpg')
for i, file in enumerate(files):
  img = cv2.imread(file)
  img = cv2.resize(img,(64,64))
  data = np.asarray(img)
  images.append(data)
  labels.append(1)


#画像読み込み
files = glob.glob('hal_train/th/*.jpg')
for i, file in enumerate(files):
  img = cv2.imread(file)
  img = cv2.resize(img,(64,64))
  data = np.asarray(img)
  images.append(data)
  labels.append(2)


images = np.array(images)
labels = np.array(labels)


#正規化
images = images / 255.0


#表示
plt.figure(figsize=(10,10))
for i in range(25):
    plt.subplot(5,5,i+1)
    plt.xticks([])
    plt.yticks([])
    plt.grid(False)
    index = random.randrange(images.shape[0])
    plt.imshow(images[index])
    plt.xlabel(str(labels[index]))
plt.show()


model = tf.keras.Sequential([
    tf.keras.layers.Conv2D(32, 3, activation='relu'),
    tf.keras.layers.MaxPool2D(2),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dense(3, activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

model.fit(images, labels, epochs=10)

model.save('hal_model.keras')

