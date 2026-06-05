import tkinter as tk
from tkinter import filedialog, messagebox
import data_manager
from newton_interpolation import NewtonInterpolation

class NewtonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("牛頓插值法分析工具")
        self.root.geometry("500x550")
        
        self.file_path = ""
        self.x_data = []
        self.y_data = []
        
        self.create_widgets()
        
    def create_widgets(self):
        # --- 檔案選擇區塊 ---
        file_frame = tk.LabelFrame(self.root, text="檔案管理", padx=10, pady=10)
        file_frame.pack(fill="x", padx=15, pady=10)
        
        self.btn_select_file = tk.Button(file_frame, text="選擇 / 建立 JSON 檔案", command=self.select_file)
        self.btn_select_file.pack(side="left", json=None)
        
        self.lbl_file_status = tk.Label(file_frame, text="尚未載入檔案", fg="red", wraplength=300, justify="left")
        self.lbl_file_status.pack(side="left", padx=10)

        # --- 資料顯示區塊 ---
        data_frame = tk.LabelFrame(self.root, text="當前資料點", padx=10, pady=10)
        data_frame.pack(fill="x", padx=15, pady=5)
        
        self.txt_data_display = tk.Text(data_frame, height=5, state="disabled", bg="#f0f0f0")
        self.txt_data_display.pack(fill="x")

        # --- 新增資料區塊 ---
        add_frame = tk.LabelFrame(self.root, text="新增資料點", padx=10, pady=10)
        add_frame.pack(fill="x", padx=15, pady=5)
        
        tk.Label(add_frame, text="x 值:").grid(row=0, column=0, sticky="e", pady=2)
        self.entry_x = tk.Entry(add_frame)
        self.entry_x.grid(row=0, column=1, padx=5, pady=2)
        
        tk.Label(add_frame, text="f(x) 值:").grid(row=1, column=0, sticky="e", pady=2)
        self.entry_y = tk.Entry(add_frame)
        self.entry_y.grid(row=1, column=1, padx=5, pady=2)
        
        self.btn_add = tk.Button(add_frame, text="確認新增", command=self.add_data, state="disabled")
        self.btn_add.grid(row=0, column=2, rowspan=2, padx=15, sticky="ns")

        # --- 預測區塊 ---
        predict_frame = tk.LabelFrame(self.root, text="牛頓插值與預測", padx=10, pady=10)
        predict_frame.pack(fill="both", expand=True, padx=15, pady=10)
        
        tk.Label(predict_frame, text="輸入預測點 x (多個點請用空格隔開):").pack(anchor="w")
        
        predict_input_frame = tk.Frame(predict_frame)
        predict_input_frame.pack(fill="x", pady=5)
        
        self.entry_predict_x = tk.Entry(predict_input_frame)
        self.entry_predict_x.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.btn_predict = tk.Button(predict_input_frame, text="執行預測", command=self.predict_data, state="disabled")
        self.btn_predict.pack(side="right")
        
        self.txt_result = tk.Text(predict_frame, bg="#eef7fa")
        self.txt_result.pack(fill="both", expand=True, pady=5)

    # --- 邏輯控制方法 ---
    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="選擇 JSON 資料檔",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if not file_path:
            if messagebox.askyesno("提示", "未選擇檔案，是否要建立新的 JSON 檔案？"):
                file_path = filedialog.asksaveasfilename(
                    title="建立新 JSON 檔案",
                    defaultextension=".json",
                    filetypes=[("JSON files", "*.json")]
                )
                if file_path:
                    data_manager.save_json_data(file_path, [], [])
        
        if file_path:
            self.file_path = file_path
            self.lbl_file_status.config(text=f"已載入: {file_path.split('/')[-1]}", fg="green")
            self.btn_add.config(state="normal")
            self.btn_predict.config(state="normal")
            self.refresh_data_display()

    def refresh_data_display(self):
        """重新從檔案載入資料並更新介面顯示"""
        self.x_data, self.y_data = data_manager.load_json_data(self.file_path)
        
        self.txt_data_display.config(state="normal")
        self.txt_data_display.delete("1.0", tk.END)
        if self.x_data:
            self.txt_data_display.insert(tk.END, f"x_data: {self.x_data}\ny_data: {self.y_data}")
        else:
            self.txt_data_display.insert(tk.END, "目前檔案中沒有任何資料點。")
        self.txt_data_display.config(state="disabled")

    def add_data(self):
        raw_x = self.entry_x.get().strip()
        raw_y = self.entry_y.get().strip()
        
        try:
            x_val = float(raw_x) if "." in raw_x else int(raw_x)
            y_val = float(raw_y) if "." in raw_y else int(raw_y)
            
            if x_val in self.x_data:
                messagebox.showwarning("警告", f"x = {x_val} 已經存在！插值法要求 x 值必須相異。")
                return
                
            self.x_data.append(x_val)
            self.y_data.append(y_val)
            data_manager.save_json_data(self.file_path, self.x_data, self.y_data)
            
            # 清空輸入框並重新整理
            self.entry_x.delete(0, tk.END)
            self.entry_y.delete(0, tk.END)
            self.refresh_data_display()
            messagebox.showinfo("成功", f"成功新增資料點: ({x_val}, {y_val})")
            
        except ValueError:
            messagebox.showerror("錯誤", "請輸入正確的數值！")

    def predict_data(self):
        if len(self.x_data) < 1:
            messagebox.showerror("錯誤", "資料點不足，無法進行預測！")
            return
            
        target_str = self.entry_predict_x.get().strip()
        if not target_str:
            messagebox.showwarning("提示", "請輸入至少一個要預測的 x 值。")
            return
            
        try:
            # 支援空格或逗號分隔
            target_str = target_str.replace(",", " ")
            targets = [float(t) if "." in t else int(t) for t in target_str.split()]
            
            # 初始化模型與擬合
            model = NewtonInterpolation()
            model.fit(self.x_data, self.y_data)
            
            # 輸出結果到文字框
            self.txt_result.delete("1.0", tk.END)
            if hasattr(model, "get_equation_string"):
                self.txt_result.insert(tk.END, f"【多項式公式】\n{model.get_equation_string()}\n")
            self.txt_result.insert(tk.END, "-"*40 + "\n【預測結果】\n")
            
            for t in targets:
                y_pred = model.predict(t)
                if hasattr(y_pred, "__len__") and len(y_pred) == 1:
                    y_pred = y_pred[0]
                self.txt_result.insert(tk.END, f"當 x = {t} ➔ 預測 y = {y_pred}\n")
                
        except Exception as e:
            messagebox.showerror("錯誤", f"計算過程中發生錯誤:\n{e}")