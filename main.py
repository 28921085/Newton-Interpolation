import tkinter as tk
from ui_manager import NewtonApp

def main():
    # 建立 Tkinter 視窗實例
    root = tk.Tk()
    
    # 將視窗丟給 UI 管理器初始化
    app = NewtonApp(root)
    
    # 啟動 UI 視窗的主事件迴圈（會持續阻斷直到視窗被關閉）
    root.mainloop()

if __name__ == "__main__":
    main()