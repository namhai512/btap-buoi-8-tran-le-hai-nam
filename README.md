# Bài tập Week 7 (Buổi 8) - AI hoạt động như thế nào?

Tổng hợp toàn bộ 14 file code mẫu chạy từ thư mục gốc `week7/` kèm kết quả thực nghiệm.

## Cách chạy
```bash
python code/01_linreg.py
# (tương tự cho các file từ 01 đến 14)
```

## Kết quả chạy 14 file code

### `01_linreg.py` (exit code: 0)
```text
He so: [ 0.88 -0.27] Chan: 1.6
RMSE: 0.71 | R2: 0.897
Du doan diem: [6.6]
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `02_gradient_descent.py` (exit code: 0)
```text
epoch 0 MSE = 30.053
epoch 500 MSE = 0.654
epoch 1000 MSE = 0.652
epoch 1500 MSE = 0.652
w = 0.873  b = 0.915
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `03_logistic.py` (exit code: 0)
```text
Accuracy: 0.867
1 gio hoc -> P(dau) = 0.004
2 gio hoc -> P(dau) = 0.023
3 gio hoc -> P(dau) = 0.131
4 gio hoc -> P(dau) = 0.492
6 gio hoc -> P(dau) = 0.976
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `04_knn_scratch.py` (exit code: 0)
```text
Accuracy (k=5): 0.978
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `05_tree.py` (exit code: 0)
```text
Accuracy: 0.933
|--- rong_canh <= 0.70
|   |--- class: 0
|--- rong_canh >  0.70
|   |--- rong_canh <= 1.55
|   |   |--- dai_canh <= 4.95
|   |   |   |--- class: 1
|   |   |--- dai_canh >  4.95
|   |   |   |--- class: 2
|   |--- rong_canh >  1.55
|   |   |--- dai_canh <= 4.85
|   |   |   |--- class: 1
|   |   |--- dai_canh >  4.85
|   |   |   |--- class: 2
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `06_kmeans_scratch.py` (exit code: 0)
```text
So vong lap: 8
Tam cum (thu nhap, diem chi tieu):
 [[29.  73.5]
 [60.3 49. ]
 [88.3 24.9]]
Kich thuoc cum: [50 60 40]
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `07_qlearning.py` (exit code: 0)
```text
v v > v
v v X v
v v v v
> > > G
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `08_perceptron.py` (exit code: 0)
```text
AND: w=[0.2 0.1], b=-0.2, accuracy=1.00
OR: w=[0.1 0.1], b=0.0, accuracy=1.00
XOR: w=[-0.1  0. ], b=0.1, accuracy=0.50
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `09_forward_backward.py` (exit code: 0)
```text
h = [0.646 0.668]  p = 0.542  L = 0.21
dL/dW2 = [-0.147 -0.152]
dL/dW1 =
 [[-0.036  0.025]
 [-0.     0.   ]]
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `10_mlp_scratch.py` (exit code: 0)
```text
0 loss = 0.2749
1000 loss = 0.0135
2000 loss = 0.0023
3000 loss = 0.0012
4000 loss = 0.0008
5000 loss = 0.0006
Du doan: [0.02 0.98 0.98 0.03]
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `11_moons.py` (exit code: 0)
```text
Logistic       train=0.854  test=0.908
k-NN (k=5)     train=0.929  test=0.950
Cay (depth=4)  train=0.904  test=0.908
MLP (16,16)    train=0.925  test=0.942
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `12_digits.py` (exit code: 0)
```text
So mau: 1797 | dac trung: 64 | lop: 10
Train acc: 1.0
Test  acc: 0.976
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `13_conv.py` (exit code: 0)
```text
Kich thuoc anh: (8, 8) -> ban do dac trung: (6, 6)
[[-34 -22 -22  31  56   9]
 [-17 -35 -35  42  52   5]
 [ -5 -42 -42  30  46  14]
 [ -2 -17 -34 -18  26  35]
 [ -8  -5 -11 -41  -7  46]
 [-23 -21  -1 -26  -2  47]]
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```

### `14_regularization.py` (exit code: 0)
```text
Khong dieu chuan         train=0.906  test=0.850
Weight decay (alpha=1)   train=0.883  test=0.858
Early stopping           train=0.778  test=0.800
STDERR:
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
OpenBLAS WARNING - could not determine the L2 cache size on this system, assuming 256k
```
