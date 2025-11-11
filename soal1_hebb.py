print("=" * 70)
print("JARINGAN HEBB UNTUK PENGENALAN POLA X DAN +")
print("=" * 70)

# ============================================================================
# 1. INPUT PATTERNS - VEKTOR INPUT DARI POLA
# ============================================================================
print("\n" + "=" * 70)
print("LANGKAH 1: INPUT PATTERNS - VEKTOR INPUT DARI POLA")
print("=" * 70 + "\nKonversi: # = 1, . = -1")

pola_x = [['#', '.', '.', '.', '#'], ['.', '#', '.', '#', '.'], 
          ['.', '.', '#', '.', '.'], ['.', '#', '.', '#', '.'], 
          ['#', '.', '.', '.', '#']]
pola_plus = [['.', '.', '#', '.', '.'], ['.', '.', '#', '.', '.'], 
             ['#', '#', '#', '#', '#'], ['.', '.', '#', '.', '.'], 
             ['.', '.', '#', '.', '.']]

P_x, P_plus = [[1 if px == '#' else -1 for row in p for px in row] for p in [pola_x, pola_plus]]
t_x, t_plus = 1, -1

print("\nPola X:")
for b in pola_x: print("  " + " ".join(b))
print(f"\nVektor Input P(X) = {P_x}\nTarget t(X) = {t_x}")

print("\n" + "-" * 70 + "\nPola +:")
for b in pola_plus: print("  " + " ".join(b))
print(f"\nVektor Input P(+) = {P_plus}\nTarget t(+) = {t_plus}")

# ============================================================================
# 2. DELTA Wi = Pi(x) * t - HITUNG PERUBAHAN BOBOT
# ============================================================================
print("\n" + "=" * 70)
print("LANGKAH 2: HITUNG ΔWi = Pi(x) * t")
print("=" * 70)

deltaW_x, deltaW_plus = [[p * t for p in P] for P, t in [(P_x, t_x), (P_plus, t_plus)]]

print(f"\nUntuk Pola X (t = {t_x}):\nΔW(X) = P(X) * t(X) = {deltaW_x}")
print(f"\nUntuk Pola + (t = {t_plus}):\nΔW(+) = P(+) * t(+) = {deltaW_plus}")

# ============================================================================
# 3. PROSES TRAINING - W_NEW (SEMUA POLA)
# ============================================================================
print("\n" + "=" * 70)
print("LANGKAH 3: PROSES TRAINING - W_NEW")
print("=" * 70 + "\nW_new = W_old + ΔW(X) + ΔW(+)")

n = len(P_x)
W_old = [0] * n
W_new = [deltaW_x[i] + deltaW_plus[i] for i in range(n)]

print(f"\nW_old (inisialisasi) = {W_old}\n\nPerhitungan W_new untuk semua pola (i = 1 sampai {n}):")
print("-" * 70)
for i in range(n):
    print(f"W{i+1} = {W_old[i]:2} + {deltaW_x[i]:2} + {deltaW_plus[i]:2} = {W_new[i]:2}")
print(f"\nW_new (final) = {W_new}")

# ============================================================================
# 4. DELTA B = t (ATAS DAN BAWAH)
# ============================================================================
print("\n" + "=" * 70)
print("LANGKAH 4: HITUNG ΔB = t")
print("=" * 70)

deltaB_x, deltaB_plus = t_x, t_plus
print(f"\nUntuk Pola X: ΔB(X) = t(X) = {deltaB_x}\nUntuk Pola +: ΔB(+) = t(+) = {deltaB_plus}")

# ============================================================================
# 5. B_NEW (GANTI t DENGAN DELTA B)
# ============================================================================
print("\n" + "=" * 70)
print("LANGKAH 5: HITUNG B_NEW")
print("=" * 70 + "\nB_new = B_old + ΔB(X) + ΔB(+)")

B_old, B_new = 0, deltaB_x + deltaB_plus
print(f"\nB_old (inisialisasi) = {B_old}\nB_new = {B_old} + {deltaB_x} + {deltaB_plus} = {B_new}")

# ============================================================================
# 6. TESTING JARINGAN - RUMUS NET (B DI BELAKANG)
# ============================================================================
print("\n" + "=" * 70)
print("LANGKAH 6: TESTING JARINGAN")
print("=" * 70 + "\nRumus: net = Σ(Pi * Wi) + B")

hitung_net = lambda P, W, B: (sum(p * w for p, w in zip(P, W)), sum(p * w for p, w in zip(P, W)) + B)

print("\n" + "-" * 70 + "\nTESTING POLA X:\n" + "-" * 70)
sum_x, net_x = hitung_net(P_x, W_new, B_new)
print(f"Σ(Pi * Wi) = {sum_x}\nnet(X) = {sum_x} + {B_new} = {net_x}")

print("\n" + "-" * 70 + "\nTESTING POLA +:\n" + "-" * 70)
sum_plus, net_plus = hitung_net(P_plus, W_new, B_new)
print(f"Σ(Pi * Wi) = {sum_plus}\nnet(+) = {sum_plus} + {B_new} = {net_plus}")

# ============================================================================
# 7. FUNGSI AKTIVASI
# ============================================================================
print("\n" + "=" * 70)
print("LANGKAH 7: FUNGSI AKTIVASI")
print("=" * 70)
print("f(n) = 1,  jika n >= 0")
print("f(n) = -1, jika n < 0")

def fungsi_aktivasi(net):
    """Fungsi aktivasi bipolar"""
    return 1 if net >= 0 else -1

# Output pola X
output_x = fungsi_aktivasi(net_x)
print(f"\nPola X:")
print(f"  net(X) = {net_x}")
print(f"  f(net) = {output_x} (karena {net_x} {'>=': <2} 0)")

# Output pola +
output_plus = fungsi_aktivasi(net_plus)
print(f"\nPola +:")
print(f"  net(+) = {net_plus}")
print(f"  f(net) = {output_plus} (karena {net_plus} {'>=': <2} 0)" if net_plus >= 0 else f"  f(net) = {output_plus} (karena {net_plus} < 0)")

# ============================================================================
# 8. KESIMPULAN
# ============================================================================
print("\n" + "=" * 70)
print("LANGKAH 8: KESIMPULAN")
print("=" * 70)

print("\nRINGKASAN HASIL:")
print("-" * 70)
print(f"{'Pola':<10} {'Target':<10} {'Output':<10} {'Status':<15}")
print("-" * 70)
print(f"{'X':<10} {t_x:<10} {output_x:<10} {'✓ BENAR' if output_x == t_x else '✗ SALAH':<15}")
print(f"{'+':<10} {t_plus:<10} {output_plus:<10} {'✓ BENAR' if output_plus == t_plus else '✗ SALAH':<15}")
print("-" * 70)

print("\nKESIMPULAN AKHIR:")
if output_x == t_x and output_plus == t_plus:
    print("✓ BERHASIL: Jaringan Hebb dapat membedakan pola X dan + dengan benar")
    print("✓ Semua output sesuai dengan target yang diharapkan")
else:
    print("✗ GAGAL: Jaringan Hebb tidak dapat membedakan pola dengan benar")
    if output_x != t_x:
        print(f"  - Pola X salah: output {output_x}, seharusnya {t_x}")
    if output_plus != t_plus:
        print(f"  - Pola + salah: output {output_plus}, seharusnya {t_plus}")

print("\n" + "=" * 70)
print("SELESAI")
print("=" * 70)