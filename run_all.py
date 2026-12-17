"""
Chạy toàn bộ 14 file code Python trong thư mục code/ theo đúng thứ tự.
Cách dùng: python run_all.py
"""
import glob
import os
import subprocess
import sys

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    code_dir = os.path.join(base_dir, "code")
    out_dir = os.path.join(base_dir, "outputs")
    os.makedirs(out_dir, exist_ok=True)

    py_files = sorted(glob.glob(os.path.join(code_dir, "*.py")))
    if not py_files:
        print("Không tìm thấy file .py nào trong thư mục code/")
        return

    print(f"Tìm thấy {len(py_files)} file. Bắt đầu chạy...\n")

    summary_lines = []
    for fpath in py_files:
        fname = os.path.basename(fpath)
        print(f"=== {fname} ===")
        proc = subprocess.run(
            [sys.executable, fpath],
            cwd=base_dir,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )
        out = proc.stdout.strip()
        err = proc.stderr.strip()

        if out:
            print(out)
        if err and proc.returncode != 0:
            print("LỖI:", err)
        print(f"[Exit code: {proc.returncode}]\n")

        # Lưu output từng file
        out_path = os.path.join(out_dir, os.path.splitext(fname)[0] + ".txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(out + (f"\nSTDERR:\n{err}" if err else "") + "\n")

        summary_lines.append(f"=== {fname} (exit code: {proc.returncode}) ===")
        summary_lines.append(out if out else "(không có output)")
        if err and proc.returncode != 0:
            summary_lines.append("STDERR:\n" + err)
        summary_lines.append("")

    # Lưu tổng hợp tất cả kết quả vào 1 file text
    all_out_path = os.path.join(base_dir, "all_outputs.txt")
    with open(all_out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(summary_lines))

    print(f"Hoàn tất! Đã lưu kết quả từng file vào outputs/ và tổng hợp vào all_outputs.txt")

if __name__ == "__main__":
    main()
