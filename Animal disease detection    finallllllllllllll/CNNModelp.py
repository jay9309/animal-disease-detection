def main():
    import numpy as np
    import matplotlib.pyplot as plt
    from keras.models import Sequential
    from keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
    from keras.preprocessing.image import ImageDataGenerator
    from keras import optimizers
    import os

    # ✅ Use relative path (BEST PRACTICE)
    basepath = os.getcwd()

    # Initializing CNN
    classifier = Sequential()

    # Convolution + Pooling layers
    classifier.add(Conv2D(32, (3,3), activation='relu', input_shape=(64,64,3)))
    classifier.add(MaxPooling2D(pool_size=(2,2)))

    classifier.add(Conv2D(32, (3,3), activation='relu'))
    classifier.add(MaxPooling2D(pool_size=(2,2)))

    classifier.add(Conv2D(64, (3,3), activation='relu'))
    classifier.add(MaxPooling2D(pool_size=(2,2)))

    # Flatten
    classifier.add(Flatten())

    # Fully connected layers
    classifier.add(Dense(256, activation='relu'))
    classifier.add(Dropout(0.5))
    classifier.add(Dense(4, activation='softmax'))  # number of diseases

    # Compile model
    classifier.compile(
        optimizer=optimizers.Adam(learning_rate=0.0001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    # Data generators
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True
    )

    test_datagen = ImageDataGenerator(rescale=1./255)

    training = train_datagen.flow_from_directory(
        basepath + "/training",
        target_size=(64,64),
        batch_size=32,
        class_mode='categorical'
    )

    testing = test_datagen.flow_from_directory(
        basepath + "/testing",
        target_size=(64,64),
        batch_size=32,
        class_mode='categorical'
    )

    # Train model
    history = classifier.fit(
        training,
        epochs=30,
        validation_data=testing
    )

    # Save model
    classifier.save(basepath + "/animal_model.h5")

    # Accuracy & loss plots
    plt.plot(history.history['accuracy'])
    plt.plot(history.history['val_accuracy'])
    plt.title('Model Accuracy')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.legend(['Train', 'Validation'])
    plt.savefig(basepath + "/accuracy.png")
    plt.show()

    plt.plot(history.history['loss'])
    plt.plot(history.history['val_loss'])
    plt.title('Model Loss')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend(['Train', 'Validation'])
    plt.savefig(basepath + "/loss.png")
    plt.show()

    return "Model training completed successfully"
