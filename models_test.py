 
import tensorflow as tf
from traffic import x_test, y_test

model = tf.keras.models.load_model("models/16_filters_model.keras")
model.evaluate(x_test,  y_test, verbose=2)
