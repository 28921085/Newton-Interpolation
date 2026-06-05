import tkinter as tk
from tkinter import messagebox


def convert_to_seconds():
    try:
        # 取得輸入值，若為空字串則預設為 0
        days = int(entry_days.get() or 0)
        hours = int(entry_hours.get() or 0)
        minutes = int(entry_minutes.get() or 0)
        seconds = int(entry_seconds.get() or 0)

        # 檢查是否輸入負數
        if days < 0 or hours < 0 or minutes < 0 or seconds < 0:
            raise ValueError("數值不能為負數")

        # 計算總秒數
        total_seconds = (
            (days * 24 * 365)  # 這裡原邏輯有誤，1天應該是 24 小時
            # 修正計算公式：
            # 天轉換成秒: days * 24 * 60 * 60
            # 小時轉換成秒: hours * 60 * 60
            # 分鐘轉換成秒: minutes * 60
        )

        total_seconds = (
            (days * 24 * 60 * 60)
            + (hours * 60 * 60)
            + (minutes * 60)
            + seconds
        )

        # 顯示結果
        label_result.config(text=f"總秒數：{total_seconds:,} 秒", fg="#1b5e20")

    except ValueError as e:
        # 錯誤處理（例如輸入了文字或負數）
        messagebox.showerror("輸入錯誤", "請輸入有效的正整數！")


# 建立主視窗
root = tk.Tk()
root.title("時間轉換秒數計算器")
root.geometry("350x280")
root.resizable(False, False)

# 設定統一的字型與間距
font_style = ("Microsoft JhengHei", 11)
pad_options = {"padx": 10, "pady": 8}

# 建立輸入介面的容器
frame = tk.Frame(root)
frame.pack(pady=15)

# 設定標籤與輸入框的設定檔
fields = [("天：", "entry_days"), ("小時：", "entry_hours"), ("分鐘：", "entry_minutes"), ("秒：", "entry_seconds")]

entries = {}

# 動態產生輸入欄位
for i, (label_text, name) in enumerate(fields):
    lbl = tk.Label(frame, text=label_text, font=font_style)
    lbl.grid(row=i, column=0, sticky="e", **pad_options)

    entry = tk.Entry(frame, font=font_style, width=15, justify="center")
    entry.grid(row=i, column=1, **pad_options)
    entry.insert(0, "0")  # 預設值為 0
    entries[name] = entry

# 方便後續調用
entry_days = entries["entry_days"]
entry_hours = entries["entry_hours"]
entry_minutes = entries["entry_minutes"]
entry_seconds = entries["entry_seconds"]

# 轉換按鈕
btn_convert = tk.Button(
    root,
    text="開始轉換",
    font=("Microsoft JhengHei", 11, "bold"),
    bg="#0288d1",
    fg="white",
    command=convert_to_seconds,
)
btn_convert.pack(pady=5)

# 結果顯示標籤
label_result = tk.Label(root, text="總秒數：0 秒", font=("Microsoft JhengHei", 12, "bold"), fg="#555555")
label_result.pack(pady=10)

# 啟動主程式循環
root.mainloop()