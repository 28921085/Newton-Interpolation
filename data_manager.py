import json
import os

def load_json_data(file_path):
    """讀取 JSONL 檔案，逐行解析出 x_data 與 y_data"""
    x_data = []
    y_data = []
    
    if not os.path.exists(file_path):
        return x_data, y_data

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:  # 跳過空行
                    continue
                try:
                    data = json.loads(line)
                    if "x" in data and "y" in data:
                        x_data.append(data["x"])
                        y_data.append(data["y"])
                except json.JSONDecodeError:
                    print(f"⚠️ 第 {line_num} 行格式損毀，已自動忽略該行資料。")
    except Exception as e:
        print(f"⚠️ 讀取檔案時發生錯誤: {e}")
        
    return x_data, y_data

def save_json_data(file_path, x_data, y_data):
    """
    覆寫整個 JSONL 檔案（主要用於初始化、重置或批量更改檔案時）
    這裡維持傳入整個 list 的介面，以符合 ui_manager 原有的呼叫模式
    """
    with open(file_path, "w", encoding="utf-8") as f:
        for x, y in zip(x_data, y_data):
            # 每一行寫入一個獨立的 JSON 物件，後面接換行符號
            json_line = json.dumps({"x": x, "y": y}, ensure_ascii=False)
            f.write(json_line + "\n")

def append_single_data(file_path, x, y):
    """
    【全新功能】專為 JSONL 設計的高效方法！
    不需讀取整份檔案，直接在檔案尾端附加一行新資料
    """
    with open(file_path, "a", encoding="utf-8") as f:
        json_line = json.dumps({"x": x, "y": y}, ensure_ascii=False)
        f.write(json_line + "\n")