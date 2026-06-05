import numpy as np
import matplotlib.pyplot as plt

class NewtonInterpolation:
    def __init__(self):
        """
        初始化牛頓插值法類別
        """
        self.x_data = np.array([], dtype=float)
        self.y_data = np.array([], dtype=float)
        self.coef = np.array([], dtype=float)  # 儲存均差表對角線的係數 (a_0, a_1, ..., a_n)

    def fit(self, x: list or np.ndarray, y: list or np.ndarray):
        """
        傳入已知資料點並計算牛頓插值係數
        """
        self.x_data = np.array(x, dtype=float)
        self.y_data = np.array(y, dtype=float)
        n = len(self.x_data)
        
        if n != len(self.y_data):
            raise ValueError("X 和 Y 的資料點數量必須相同！")
        
        # 建立均差表 (Divided Difference Table)
        # 這裡我們只保留需要的對角線或動態更新，但為了直觀，先建立一個 n x n 表格
        pyramid = np.zeros((n, n))
        pyramid[:, 0] = self.y_data  # 第一欄是 y 本身

        for j in range(1, n):
            for i in range(n - j):
                pyramid[i, j] = (pyramid[i + 1, j - 1] - pyramid[i, j - 1]) / (self.x_data[i + j] - self.x_data[i])
        
        # 均差表的第一列即為牛頓多項式的係數
        self.coef = pyramid[0, :]

    def predict(self, x_new: float or np.ndarray) -> np.ndarray:
        """
        根據計算出的多次函式，預測新 X 點的 Y 值 (使用 Horner's Method 提高計算效率)
        """
        if len(self.coef) == 0:
            raise RuntimeError("請先調用 fit() 方法傳入資料進行擬合！")
            
        x_new = np.array(x_new, dtype=float)
        n = len(self.coef) - 1
        
        # 使用 Horner's 演算法架構由後往前計算： p_n(x) = a_0 + (x - x_0)(a_1 + (x - x_1)(...))
        p = self.coef[n] * np.ones_like(x_new)
        for k in range(n - 1, -1, -1):
            p = self.coef[k] + (x_new - self.x_data[k]) * p
        return p

    def get_equation_string(self) -> str:
        """
        回傳目前擬合出的多次函式數學表示式字串
        """
        if len(self.coef) == 0:
            return "尚未擬合任何資料"
        
        terms = [f"{self.coef[0]:.4f}"]
        for i in range(1, len(self.coef)):
            factor = "".join([f"(x - {self.x_data[j]:.1f})" for j in range(i)])
            terms.append(f"{self.coef[i]:+.4f} * {factor}")
        
        return "P(x) = " + " ".join(terms)
    
