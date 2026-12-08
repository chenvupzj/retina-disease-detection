import local_db as db
#!/usr/bin/env python
# coding: utf-8



#按資料夾圖片匯入時間處理
#所以處理完的圖片在processedImage資料夾裡面是按照orginalImage資料夾的排序是一樣的

import cv2
import os
import numpy as np

def img_processing():
    # 輸入和輸出的資料夾路徑 
    input_folder = "./orginalfilebynew"  # 輸入資料夾路徑
    output_folder = "./processedfilebynew"# 輸出資料夾路徑
    # 確保輸出資料夾存在
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # 列出輸入資料夾內的圖片檔案，按照創建時間排序
    image_files = [f for f in os.listdir(input_folder) if os.path.isfile(os.path.join(input_folder, f))]
    image_files.sort(key=lambda x: os.stat(os.path.join(input_folder, x)).st_ctime)
    
    for filename in image_files:
        read_path = os.path.join(input_folder, filename)
    
        # 讀取圖片
        img = cv2.imread(read_path)
        img = cv2.resize(img, (224, 224))
    
        # 對圖片進行預處理
        img1 = cv2.imread(read_path)
        imgr = img1[:, :, 0]
        imgg = img1[:, :, 1]
        imgb = img1[:, :, 2]
    
        claher = cv2.createCLAHE(clipLimit=2, tileGridSize=(10, 10))
        claheg = cv2.createCLAHE(clipLimit=2, tileGridSize=(10, 10))
        claheb = cv2.createCLAHE(clipLimit=2, tileGridSize=(10, 10))
        cllr = claher.apply(imgr)
        cllg = claheg.apply(imgg)
        cllb = claheb.apply(imgb)
    
        img1 = np.dstack((cllr, cllg, cllb))
        img1 = cv2.resize(img1, (224, 224))
    
        # 將預處理後的圖片儲存到輸出資料夾
        output_path = os.path.join(output_folder, filename)
        cv2.imwrite(output_path, img1)
    
    # 提示處理完成
    print("圖片預處理完成，已儲存到輸出資料夾中。")
    







