import local_db as db
#只呼叫資料夾中最新的圖片

import os
import numpy as np

from PIL import Image

def predict_with_h5_model(h5_model_file, image_path):
    # 載入模型
    from keras.models import load_model
    model = load_model(h5_model_file, compile=False)

    # 圖片預處理
    image = Image.open(image_path).convert("RGB")
    image = image.resize((128, 128))

    # 將圖片轉換成 NumPy 陣列
    image_array = np.array(image)

    # 對圖片進行預測
    prediction = model.predict(np.expand_dims(image_array, axis=0))

    return prediction

def img_predict():
    h5_model_file = "./Model/Model_For_APTOS.h5"
    folder_path = "./processedfilebynew"  # 指定資料夾路徑
    
    # 獲取資料夾內所有的圖片檔案路徑，並按修改時間排序
    image_files = [os.path.join(folder_path, f) for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    image_files.sort(key=os.path.getmtime, reverse=True)
    print(image_files)
    
    # 類別標籤
    class_labels = ['Mild_DR', 'Moderate_DR', 'No_DR', 'Proliferate_DR', 'Severe_DR']
    
    # 只取最新的一張照片進行預測
    if image_files:
        image_path = image_files[0]
        # 進行預測
        prediction_result = predict_with_h5_model(h5_model_file, image_path)
    
        # 取得預測結果的標籤名稱
        predicted_label = class_labels[np.argmax(prediction_result)]
    
        # 印出預測結果
        print(f"最新的圖片 {image_path} 的預測結果：{predicted_label}")
        print("預測概率：", prediction_result)
    else:
        print("資料夾裡沒有圖片檔案。")
        
    return prediction_result, predicted_label 

if __name__ == '__main__':
    img_predict()







