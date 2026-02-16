import os, sys, traceback
from PIL import Image
import numpy as np

model_path = r"c:\Users\YASH\Desktop\Animal disease detection\Animal disease detection    finallllllllllllll\animal_model2.h5"
img_path = r"c:\Users\YASH\Desktop\Animal disease detection\Animal disease detection    finallllllllllllll\testing\3\3 (1).jpg"

print('model_path exists:', os.path.exists(model_path))
print('img_path exists:', os.path.exists(img_path))

try:
    from tensorflow.keras.models import load_model
    print('tensorflow import ok')
    model = load_model(model_path, compile=False)
    print('model loaded')
    img = Image.open(img_path).convert('RGB').resize((64,64))
    arr = np.array(img).astype('float32')/255.0
    arr = arr.reshape(1,64,64,3)
    print('input shape', arr.shape)
    pred = model.predict(arr)
    print('prediction', pred)
    print('argmax', int(np.argmax(pred)))
except Exception as e:
    print('ERROR')
    traceback.print_exc()
    sys.exit(2)
