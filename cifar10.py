#載入dataset cifar-10
import tensorflow as tf
from tensorflow import keras
from keras.datasets import cifar10
(X_train,Y_train),(X_test,Y_test)=cifar10.load_data()
#印出label(y)與影像(x)的大小
print("X_train.shape: ",X_train.shape)
print("Y_train.shape: ",Y_train.shape)
print("X_test.shape: ",X_test.shape)
print("Y_test.shape: ",Y_test.shape)
#印出第一筆
print(X_train[0])
print(Y_train[0])
#印出第一張
import matplotlib.pyplot as plt
plt.imshow(X_train[0],cmap="binary")
plt.title("Label: " + str(Y_train[0]))
plt.axis("off")
plt.show()
#印出9張
sub_plot = 330
for i in range(0, 9):
  ax = plt.subplot(sub_plot + i + 1)
  ax.imshow(X_train[i],cmap="binary")
  ax.set_title("Label: " + str(Y_train[i]))
  ax.axis("off")
plt.subplots_adjust(hspace= .5)
plt.show()
#one-hot coding and normalizing 
from keras.utils import to_categorical
X_train = X_train/255
X_test = X_test/255
Y_train = to_categorical(Y_train,10)
Y_test = to_categorical(Y_test,10)
#建立model
from keras import Sequential
from keras.layers import Conv2D,MaxPooling2D,Flatten,Dense,Dropout
model = Sequential()
model.add(Conv2D(32,kernel_size=(3,3),padding="same",input_shape=X_train.shape[1:],activation="relu"))
model.add(MaxPooling2D(pool_size=(2,2)))
model.add(Dropout(0.25))
model.add(Conv2D(64,kernel_size=(3,3),padding="same",activation="relu"))
model.add(MaxPooling2D(pool_size=(2,2)))
model.add(Dropout(0.25))
model.add(Flatten())
model.add(Dense(512,activation="relu"))
model.add(Dropout(0.5))
model.add(Dense(10,activation="softmax"))
model.summary()
#training
from keras.src.optimizers import optimizer
model.compile(loss="categorical_crossentropy",optimizer="adam", metrics=["accuracy"])
history = model.fit( X_train, Y_train, validation_split=0.2,epochs=9, batch_size=128, verbose=2)
#loss圖
loss = history.history['loss']
val_loss = history.history['val_loss']
epochs = range(1, len(loss) + 1)
plt.figure(figsize=(8, 5))
plt.plot(epochs, loss, 'bo-', label='Training loss')
plt.plot(epochs, val_loss,'ro-', label='Validation loss')
plt.title('Training and validation loss')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.legend()
plt.grid()
plt.show()
#accuracy圖
plt.figure(figsize=(8, 5))
acc = history.history['accuracy']
val_acc = history.history['val_accuracy']
plt.plot(epochs, acc, 'bo-', label='Training acc')
plt.plot(epochs, val_acc,'ro-', label='Validation acc')
plt.title('Training and validation accuracy')
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend()
plt.grid()
plt.show()     
            
            
            
            
            
            