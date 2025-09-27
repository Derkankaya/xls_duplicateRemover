import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox

def select_file(prompt):
    file_path = filedialog.askopenfilename(filetypes=[("Excel Files", "*.xlsx;*.xls")])
    if file_path:
        return file_path
    else:
        messagebox.showerror("Error", "No file selected")
        return None

def compare_and_save(file1, file2):
    try:
        # Excel dosyalarını oku
        df1 = pd.read_excel(file1)
        df2 = pd.read_excel(file2)

        kimlik_sutun_adi = "Kimlik No"

        if kimlik_sutun_adi not in df1.columns or kimlik_sutun_adi not in df2.columns:
            messagebox.showerror("Error", f"'{kimlik_sutun_adi}' sütunu bulunamadı! Lütfen sütun adlarını kontrol edin.")
            return

        sadece_df1 = df1[~df1[kimlik_sutun_adi].isin(df2[kimlik_sutun_adi])]
        sadece_df2 = df2[~df2[kimlik_sutun_adi].isin(df1[kimlik_sutun_adi])]


        farkli_kayitlar = pd.concat([sadece_df1, sadece_df2], ignore_index=True)


        output_file = filedialog.asksaveasfilename(defaultextension=".xlsx",
                                                     filetypes=[("Excel Files", "*.xlsx;*.xls")],
                                                     title="Çıktı Dosyasını Kaydet")

        if output_file:

            farkli_kayitlar.to_excel(output_file, index=False)
            messagebox.showinfo("Success", f"New file created: {output_file}")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")


root = tk.Tk()
root.title("Öğrenci Listesi Karşılaştırıcı")
root.geometry("500x300")

def select_file_1():
    global file1
    file1 = select_file("Select File 1")
    if file1:
        lbl_file1.config(text=f"Selected File 1: {file1}")

def select_file_2():
    global file2
    file2 = select_file("Select File 2")
    if file2:
        lbl_file2.config(text=f"Selected File 2: {file2}")

def compare_and_save_files():
    if 'file1' in globals() and 'file2' in globals():
        compare_and_save(file1, file2)
    else:
        messagebox.showerror("Error", "Please select both files")

lbl_file1 = tk.Label(root, text="Selected File 1: Not selected", wraplength=400)
lbl_file1.pack(pady=5)

btn_file1 = tk.Button(root, text="Select File 1", command=select_file_1)
btn_file1.pack(pady=5)

lbl_file2 = tk.Label(root, text="Selected File 2: Not selected", wraplength=400)
lbl_file2.pack(pady=5)

btn_file2 = tk.Button(root, text="Select File 2", command=select_file_2)
btn_file2.pack(pady=5)

btn_compare = tk.Button(root, text="Compare and Create New File", command=compare_and_save_files)
btn_compare.pack(pady=20)

root.mainloop()