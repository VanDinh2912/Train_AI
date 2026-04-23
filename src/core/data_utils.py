# src/core/data_utils.py
from tensorflow.keras.preprocessing.image import ImageDataGenerator

def get_generators(train_dir, test_dir, target_size=(224,224), batch_size=32):
    train_datagen = ImageDataGenerator(rescale=1./255)
    test_datagen = ImageDataGenerator(rescale=1./255)

    train_generator = train_datagen.flow_from_directory(
        train_dir, target_size=target_size, batch_size=batch_size, class_mode='categorical'
    )

    test_generator = test_datagen.flow_from_directory(
        test_dir, target_size=target_size, batch_size=batch_size, class_mode='categorical'
    )

    return train_generator, test_generator
