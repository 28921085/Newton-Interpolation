import tkinter as tk
from tkinter import messagebox


# 功能 1：天/時/分/秒 -> 總秒數
def convert_to_seconds():
    try:
        days = int(entry_days.get() or 0)
        hours = int(entry_hours.get() or 0)
        minutes = int(entry_minutes.get() or 0)
        seconds = int(entry_seconds.get() or 0)

        if days < 0 or hours < 0 or minutes < 0 or seconds < 0:
            raise ValueError("數值不能為負數")

        total_seconds = (days * 86400) + (hours * 3600) + (minutes * 60) + seconds
        label_sec_result.config(text=f"總秒數：{total_seconds:,} 秒", fg="#1b5e20")

    except ValueError:
        messagebox.showerror("輸入錯誤", "請輸入有效的正整數！")


# 功能 2：總秒數 -> 天/時/分/秒 (新功能)
def convert_from_seconds():
    try:
        total_seconds = int(entry_total_sec.get() or 0)

        if total_seconds < 0:
            raise ValueError("秒數不能為負數")

        # 計算天、時、分、秒
        days = total_seconds // 86400
        remainder = total_seconds % 86400
        hours = remainder // 3600
        remainder %= 3600
        minutes = remainder // 60
        seconds = remainder % 60

        # 更新顯示結果
        result_text = f"{days} 天 {hours} 小時 {minutes} 分鐘 {seconds} 秒"
        label_time_result.config(text=result_text, fg="#0d47a1")

    except ValueError:
        messagebox.showerror("輸入錯誤", "請輸入有效的正整數秒數！")


# 建立主視窗
root = tk.Tk()
root.title("時間與秒數雙向轉換器")
root.geometry("380x480")  # 微調視窗大小以容納兩個功能
root.resizable(False, False)

font_style = ("Microsoft JhengHei", 11)
pad_options = {"padx": 10, "pady": 5}

# ================= 區塊一：時間轉秒數 =================
frame_to_sec = tk.LabelFrame(root, text=" 1. 時間 ➔ 轉為秒數 ", font=font_style, fg="#1b5e20", padx=10, pady=10)
frame_to_sec.pack(fill="x", padx=15, pady=10)

fields = [("天：", "entry_days"), ("小時：", "entry_hours"), ("分鐘：", "entry_minutes"), ("秒：", "entry_seconds")]
entries = {}

# 改為 2x2 網格佈局，節省垂直空間
for i, (label_text, name) in enumerate(fields):
    lbl = tk.Label(frame_to_sec, text=label_text, font=font_style)
    lbl.grid(row=i // 2, column=(i % 2) * 2, sticky="e", **pad_options)
    
    entry = tk.Entry(frame_to_sec, font=font_style, width=8, justify="center")
    entry.grid(row=i // 2, column=(i % 2) * 2 + 1, **pad_options)
    entry.insert(0, "0")
    entries[name] = entry

entry_days = entries["entry_days"]
entry_hours = entries["entry_hours"]
entry_minutes = entries["entry_minutes"]
entry_seconds = entries["entry_seconds"]

btn_to_sec = tk.Button(
    frame_to_sec, text="轉換成秒數", font=("Microsoft JhengHei", 10, "bold"),
    bg="#2e7d32", fg="white", command=convert_to_seconds
)
btn_to_sec.grid(row=2, column=0, columnspan=4, pady=10)

label_sec_result = tk.Label(frame_to_sec, text="總秒數：0 秒", font=("Microsoft JhengHei", 11, "bold"), fg="#555555")
label_sec_result.grid(row=3, column=0, columnspan=4)


# ================= 區塊二：秒數轉時間 (新功能) =================
frame_from_sec = tk.LabelFrame(root, text=" 2. 秒數 ➔ 轉為時間 ", font=font_style, fg="#0d47a1", padx=10, pady=10)
frame_from_sec.pack(fill="x", padx=15, pady=10)

lbl_sec = tk.Label(frame_from_sec, text="請輸入總秒數：", font=font_style)
lbl_sec.grid(row=0, column=0, sticky="e", **pad_options)

entry_total_sec = tk.Entry(frame_from_sec, font=font_style, width=15, justify="center")
entry_total_sec.grid(row=0, column=1, **pad_options)
entry_total_sec.insert(0, "0")

btn_from_sec = tk.Button(
    frame_from_sec, text="轉換成時間", font=("Microsoft JhengHei", 10, "bold"),
    bg="#1565c0", fg="white", command=convert_from_seconds
)
btn_from_sec.grid(row=1, column=0, columnspan=2, pady=10)

label_time_result = tk.Label(frame_from_sec, text="0 天 0 小時 0 分鐘 0 秒", font=("Microsoft JhengHei", 11, "bold"), fg="#555555")
label_time_result.grid(row=2, column=0, columnspan=2)


# 啟動主程式循環
root.mainloop()