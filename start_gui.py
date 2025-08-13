import os
import sys
import tkinter as tk
from tkinter import filedialog, scrolledtext, ttk
import main  # 导入主程序模块

class FileExtensionDetectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("文件扩展名检测器")
        self.root.geometry("600x400")
        self.root.resizable(True, True)

        # 设置中文字体
        self.style = ttk.Style()
        self.style.configure("TButton", font=('SimHei', 10))
        self.style.configure("TLabel", font=('SimHei', 10))

        # 创建主框架
        main_frame = ttk.Frame(root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 目录选择部分
        dir_frame = ttk.Frame(main_frame)
        dir_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(dir_frame, text="目标目录:", width=10).pack(side=tk.LEFT, padx=(0, 10))

        self.dir_var = tk.StringVar()
        dir_entry = ttk.Entry(dir_frame, textvariable=self.dir_var, width=40)
        dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

        ttk.Button(dir_frame, text="浏览...", command=self.browse_directory).pack(side=tk.RIGHT)

        # 处理按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Button(button_frame, text="开始处理", command=self.start_processing).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="退出", command=root.quit).pack(side=tk.RIGHT)

        # 输出区域
        ttk.Label(main_frame, text="处理日志:").pack(anchor=tk.W, pady=(10, 5))

        self.output_text = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, height=15)
        self.output_text.pack(fill=tk.BOTH, expand=True)
        self.output_text.config(state=tk.DISABLED)

    def browse_directory(self):
        directory = filedialog.askdirectory(title="选择要处理的目录")
        if directory:
            self.dir_var.set(directory)

    def start_processing(self):
        input_dir = self.dir_var.get()
        if not input_dir:
            self.append_output("错误: 请选择要处理的目录")
            return

        if not os.path.isdir(input_dir):
            self.append_output(f"错误: 目录 '{input_dir}' 不存在")
            return

        self.append_output(f"开始处理目录: {input_dir}")
        self.append_output("=====================================")

        # 重定向标准输出到文本框
        old_stdout = sys.stdout
        sys.stdout = self

        try:
            # 调用主程序的处理函数
            main.process_directory(input_dir)
            self.append_output("处理完成!")
        except Exception as e:
            self.append_output(f"处理出错: {e}")
        finally:
            # 恢复标准输出
            sys.stdout = old_stdout

    def append_output(self, text):
        self.output_text.config(state=tk.NORMAL)
        self.output_text.insert(tk.END, text + "\n")
        self.output_text.see(tk.END)
        self.output_text.config(state=tk.DISABLED)
        self.root.update_idletasks()  # 刷新界面

    def write(self, text):
        # 用于重定向标准输出
        self.append_output(text.rstrip())

    def flush(self):
        # 必须实现的方法，用于重定向标准输出
        pass

if __name__ == "__main__":
    root = tk.Tk()
    app = FileExtensionDetectorApp(root)
    root.mainloop()