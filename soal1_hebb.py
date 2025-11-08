"""
SOAL 1: JARINGAN HEBB - PENGENALAN POLA X DAN NON-X

Deskripsi:
- Membedakan 2 macam pola: bentuk X (diagonal) dan bentuk + (cross)
- Input: Grid 5x5 dengan "#" bernilai 1, "." bernilai -1
- Output: 1 output neuron dengan target +1 untuk kelas X, -1 untuk bukan X
- Algoritma: Hebb Learning Rule

Cara Kerja:
1. Inisialisasi bobot w=0 dan bias b=0
2. Training: untuk setiap pola
   - w = w + x * t (x=input, t=target)
   - b = b + t
3. Testing: 
   - y_in = b + Σ(x_i * w_i)
   - y = 1 jika y_in > 0, else -1

Cara Menjalankan:
    python soal1_hebb.py
"""

import numpy as np


def print_pattern(pattern, name):
    """
    Menampilkan pola dalam bentuk grid 5x5
    
    Args:
        pattern: numpy array dengan nilai 1 atau -1
        name: nama pola untuk ditampilkan
    """
    print(f"\n{name}:")
    pattern_2d = pattern.reshape(5, 5)
    for row in pattern_2d:
        print(' '.join(['#' if x == 1 else '.' for x in row]))


def train_hebb(patterns, targets):
    """
    Melatih jaringan Hebb dengan rule: w = w + x*t, b = b + t
    
    Args:
        patterns: list of numpy arrays (input patterns)
        targets: list of integers (target outputs: 1 or -1)
    
    Returns:
        weights: numpy array (bobot akhir)
        bias: float (bias akhir)
    """
    n_inputs = len(patterns[0])
    weights = np.zeros(n_inputs)  # Inisialisasi bobot = 0
    bias = 0                       # Inisialisasi bias = 0
    
    print("\n" + "="*60)
    print("PROSES TRAINING JARINGAN HEBB")
    print("="*60)
    print("\nRule: w_new = w_old + (x * t)")
    print("      b_new = b_old + t")
    
    for i, (pattern, target) in enumerate(zip(patterns, targets)):
        print(f"\n--- Iterasi {i+1} ---")
        print(f"Target: {target}")
        
        # Hebb Learning Rule
        weights_before = weights.copy()
        bias_before = bias
        
        # Update weights: w = w + x * t
        weights += pattern * target
        
        # Update bias: b = b + t
        bias += target
        
        print(f"Bias: {bias_before} + {target} = {bias}")
        print(f"Bobot diupdate untuk 25 input (contoh 5 pertama):")
        print(f"  Sebelum: {weights_before[:5]}")
        print(f"  Sesudah: {weights[:5]}")
    
    print("\n" + "="*60)
    print("HASIL TRAINING")
    print("="*60)
    print(f"Bias akhir: {bias}")
    print(f"Bobot akhir (5 pertama dari 25): {weights[:5]}")
    print(f"Bobot akhir (5 terakhir dari 25): {weights[-5:]}")
    
    return weights, bias


def test_hebb(pattern, weights, bias, name):
    """
    Menguji jaringan Hebb pada pola tertentu
    
    Args:
        pattern: numpy array (input pattern)
        weights: numpy array (bobot hasil training)
        bias: float (bias hasil training)
        name: string (nama test untuk display)
    
    Returns:
        y: output klasifikasi (1 atau -1)
    """
    # Hitung y_in = b + sum(x_i * w_i)
    y_in = bias + np.dot(pattern, weights)
    
    # Fungsi aktivasi
    if y_in > 0:
        y = 1
    elif y_in < 0:
        y = -1
    else:
        y = 0
    
    print(f"\n{name}:")
    print(f"  y_in = bias + Σ(x_i * w_i)")
    print(f"  y_in = {bias} + {np.dot(pattern, weights):.2f}")
    print(f"  y_in = {y_in:.2f}")
    print(f"  Output y = {y}")
    
    if y == 1:
        print(f"  → Klasifikasi: KELAS X (diagonal)")
    elif y == -1:
        print(f"  → Klasifikasi: KELAS BUKAN X (non-diagonal)")
    else:
        print(f"  → Klasifikasi: TIDAK TERDEFINISI")
    
    return y


def main():
    """Fungsi utama untuk menjalankan program"""
    
    print("="*60)
    print("SOAL 1: JARINGAN HEBB - PENGENALAN POLA")
    print("="*60)
    
    # ========================================
    # DEFINISI POLA
    # ========================================
    
    # Pola 1: Bentuk X (diagonal)
    # Target: +1 (kelas X)
    pola1 = np.array([
        1, -1, -1, -1,  1,   # # . . . #
       -1,  1, -1,  1, -1,   # . # . # .
       -1, -1,  1, -1, -1,   # . . # . .
       -1,  1, -1,  1, -1,   # . # . # .
        1, -1, -1, -1,  1    # # . . . #
    ])
    
    # Pola 2: Bentuk + (cross/silang)
    # Target: -1 (kelas bukan X)
    pola2 = np.array([
       -1, -1,  1, -1, -1,   # . . # . .
       -1, -1,  1, -1, -1,   # . . # . .
        1,  1,  1,  1,  1,   # # # # # #
       -1, -1,  1, -1, -1,   # . . # . .
       -1, -1,  1, -1, -1    # . . # . .
    ])
    
    # Tampilkan pola
    print("\nINPUT PATTERNS:")
    print_pattern(pola1, "Pola 1 - Bentuk X (Target: +1)")
    print_pattern(pola2, "Pola 2 - Bentuk + (Target: -1)")
    
    # ========================================
    # TRAINING
    # ========================================
    
    patterns = [pola1, pola2]
    targets = [1, -1]
    
    weights, bias = train_hebb(patterns, targets)
    
    # ========================================
    # TESTING
    # ========================================
    
    print("\n" + "="*60)
    print("TESTING JARINGAN HEBB")
    print("="*60)
    
    result1 = test_hebb(pola1, weights, bias, "Test dengan Pola 1 (X)")
    result2 = test_hebb(pola2, weights, bias, "Test dengan Pola 2 (+)")
    
    # ========================================
    # KESIMPULAN
    # ========================================
    
    print("\n" + "="*60)
    print("KESIMPULAN")
    print("="*60)
    
    success = (result1 == 1 and result2 == -1)
    
    if success:
        print("\n✓ Jaringan Hebb BERHASIL membedakan kedua pola!")
        print("  - Pola X (diagonal) terklasifikasi dengan benar: +1")
        print("  - Pola + (cross) terklasifikasi dengan benar: -1")
    else:
        print("\n✗ Jaringan Hebb gagal membedakan pola")
    
    print("\nPenjelasan:")
    print("- Jaringan Hebb belajar dari 2 pola dengan target berbeda")
    print("- Bobot mencerminkan korelasi antara posisi pixel dan kelas")
    print("- Pixel yang aktif (#=1) pada pola X memiliki bobot positif")
    print("- Pixel yang aktif pada pola + memiliki bobot negatif")
    print("="*60)


if __name__ == "__main__":
    main()