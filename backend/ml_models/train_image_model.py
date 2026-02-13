import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint, ReduceLROnPlateau
import numpy as np
import cv2

class MedicalImageClassifier:
    def __init__(self, num_classes, img_size=(224, 224)):
        self.num_classes = num_classes
        self.img_size = img_size
        self.model = None
        
    def build_model(self):
        """Build CNN model using transfer learning with MobileNetV2"""
        base_model = MobileNetV2(
            input_shape=(*self.img_size, 3),
            include_top=False,
            weights='imagenet'
        )
        
        # Freeze base model layers
        base_model.trainable = False
        
        # Add custom classification head
        x = base_model.output
        x = GlobalAveragePooling2D()(x)
        x = Dense(256, activation='relu')(x)
        x = Dropout(0.5)(x)
        x = Dense(128, activation='relu')(x)
        x = Dropout(0.3)(x)
        predictions = Dense(self.num_classes, activation='softmax')(x)
        
        self.model = Model(inputs=base_model.input, outputs=predictions)
        
        self.model.compile(
            optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return self.model
    
    def fine_tune(self, unfreeze_layers=50):
        """Unfreeze top layers for fine-tuning"""
        base_model = self.model.layers[0]
        base_model.trainable = True
        
        for layer in base_model.layers[:-unfreeze_layers]:
            layer.trainable = False
        
        self.model.compile(
            optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
    
    def train(self, train_generator, val_generator, epochs=50):
        """Train the model"""
        callbacks = [
            EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True),
            ModelCheckpoint('../../models/image_model_best.h5', save_best_only=True),
            ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=5, min_lr=1e-7)
        ]
        
        history = self.model.fit(
            train_generator,
            validation_data=val_generator,
            epochs=epochs,
            callbacks=callbacks
        )
        
        return history
    
    def predict_image(self, image_path):
        """Predict disease from medical image"""
        img = cv2.imread(image_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = cv2.resize(img, self.img_size)
        img = img / 255.0
        img = np.expand_dims(img, axis=0)
        
        predictions = self.model.predict(img)
        predicted_class = np.argmax(predictions[0])
        confidence = predictions[0][predicted_class] * 100
        
        return predicted_class, confidence, predictions[0]
    
    def save_model(self, model_path='../../models/image_model.h5'):
        """Save trained model"""
        self.model.save(model_path)
    
    def load_model(self, model_path='../../models/image_model.h5'):
        """Load trained model"""
        self.model = tf.keras.models.load_model(model_path)


def create_data_generators(train_dir, val_dir, img_size=(224, 224), batch_size=32):
    """Create data generators with augmentation"""
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        zoom_range=0.2,
        shear_range=0.2,
        fill_mode='nearest'
    )
    
    val_datagen = ImageDataGenerator(rescale=1./255)
    
    train_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=img_size,
        batch_size=batch_size,
        class_mode='categorical'
    )
    
    val_generator = val_datagen.flow_from_directory(
        val_dir,
        target_size=img_size,
        batch_size=batch_size,
        class_mode='categorical'
    )
    
    return train_generator, val_generator


if __name__ == "__main__":
    # Example usage
    print("Medical Image Classification Model")
    print("=" * 50)
    
    # Define classes (example for skin diseases)
    classes = ['Normal', 'Melanoma', 'Basal Cell Carcinoma', 'Actinic Keratosis', 
               'Benign Keratosis', 'Dermatofibroma', 'Vascular Lesion']
    
    # Initialize model
    classifier = MedicalImageClassifier(num_classes=len(classes))
    
    # Build model
    print("\nBuilding model...")
    model = classifier.build_model()
    print(model.summary())
    
    print("\nModel architecture created successfully!")
    print("\nTo train the model:")
    print("1. Organize images in train/ and val/ directories")
    print("2. Each subdirectory should represent a class")
    print("3. Run training with your dataset")
    
    # Uncomment below to train with actual data
    # train_gen, val_gen = create_data_generators('data/train', 'data/val')
    # history = classifier.train(train_gen, val_gen, epochs=50)
    # classifier.save_model()
