import numpy as np
import random
import math

# ============================================================================
# TAHAP 1: PERSIAPAN & DEFINISI MASALAH
# ============================================================================

print("="*70)
print("SIMULATED ANNEALING - STEP BY STEP")
print("="*70)

# Koefisien dari 8 persamaan (Matriks A)
coefficients = np.array([
    [-3, 2, -3, -3, 0, 2, -2, 2],
    [-1, -2, -3, -4, 2, -3, 2, 5],
    [5, -3, 4, 4, 4, -1, 4, -2],
    [-2, 1, 4, -1, -3, 0, -1, 5],
    [3, 0, -4, -4, -3, -1, 3, 4],
    [-3, -4, 4, -1, -4, -2, 1, -3],
    [-2, 5, -1, 4, -2, -3, -3, 3],
    [3, 1, 4, 0, 0, -2, 4, -1]
])

# Hasil dari masing-masing persamaan (Vektor b)
results = np.array([-51, -53, 105, -61, 14, -51, -47, 46])

# Solusi sebenarnya (untuk validasi)
true_solution = np.array([10, 1, -2, 7, 1, 8, 9, -3])

print("\n📋 SISTEM PERSAMAAN LINEAR:")
print("-" * 70)
for i in range(8):
    eq = f"f{i+1}(x) = "
    terms = []
    for j in range(8):
        coef = coefficients[i][j]
        if coef >= 0 and len(terms) > 0:
            terms.append(f"+ {coef}X{j+1}")
        else:
            terms.append(f"{coef}X{j+1}")
    print(f"{eq}{' '.join(terms)} = {results[i]}")

print("\n✓ Target: Cari nilai X1 sampai X8")
print("✓ Solusi sebenarnya: X =", true_solution)

# ============================================================================
# TAHAP 2: DEFINISI FUNGSI ERROR
# ============================================================================

def calculate_error(x):
    """
    Menghitung total error dari solusi x
    Error = sum of squared differences
    """
    predictions = np.dot(coefficients, x)
    errors = predictions - results
    total_error = np.sum(errors ** 2)
    return total_error

def show_equation_details(x, show_all=False):
    """Menampilkan detail perhitungan setiap persamaan"""
    predictions = np.dot(coefficients, x)
    print("\n📊 DETAIL PERSAMAAN:")
    print("-" * 70)
    print(f"{'No':<4} {'Prediksi':<12} {'Aktual':<12} {'Error':<12} {'Status'}")
    print("-" * 70)
    total_error = 0
    for i in range(8):
        error = abs(predictions[i] - results[i])
        total_error += error ** 2
        status = "✓" if error < 1 else "✗"
        if show_all or i < 3 or i == 7:  # Tampilkan beberapa contoh
            print(f"{i+1:<4} {predictions[i]:<12.4f} {results[i]:<12} {error:<12.4f} {status}")
    if not show_all:
        print("     ... (persamaan lainnya) ...")
    print("-" * 70)
    print(f"TOTAL ERROR (Sum of Squared): {total_error:.6f}")
    return total_error

# ============================================================================
# TAHAP 3: FUNGSI GENERATE NEIGHBOR
# ============================================================================

def generate_neighbor(x, temperature):
    """
    Membuat solusi tetangga dengan modifikasi acak
    Strategi: modifikasi lebih agresif di awal, lebih halus di akhir
    """
    neighbor = x.copy()
    
    # Strategi 1: Kadang ubah beberapa variabel sekaligus (20% chance)
    if random.random() < 0.2 and temperature > 100:
        num_changes = random.randint(1, 3)
        indices = random.sample(range(len(x)), num_changes)
        for idx in indices:
            change = random.uniform(-temperature * 0.3, temperature * 0.3)
            neighbor[idx] += change
        return neighbor, indices[0], change  # Return first index untuk display
    
    # Strategi 2: Ubah satu variabel
    idx = random.randint(0, len(x) - 1)
    
    # Range perubahan adaptif berdasarkan temperature
    if temperature > 1000:
        change = random.uniform(-5, 5)  # Eksplorasi luas
    elif temperature > 100:
        change = random.uniform(-2, 2)  # Eksplorasi medium
    else:
        change = random.uniform(-0.5, 0.5)  # Fine tuning
    
    neighbor[idx] += change
    return neighbor, idx, change

# ============================================================================
# TAHAP 4: SIMULATED ANNEALING DENGAN DETAIL
# ============================================================================

def simulated_annealing_detailed():
    """
    Implementasi Simulated Annealing dengan print step-by-step
    """
    
    # Parameter - DITINGKATKAN untuk hasil lebih baik
    initial_temp = 5000      # Lebih tinggi untuk eksplorasi lebih luas
    cooling_rate = 0.99      # Lebih lambat untuk konvergensi lebih halus
    min_temp = 0.0001        # Lebih rendah untuk fine-tuning
    max_iterations = 100000  # Lebih banyak iterasi
    
    print("\n" + "="*70)
    print("TAHAP 3: INISIALISASI")
    print("="*70)
    print(f"🌡️  Temperatur Awal    : {initial_temp}")
    print(f"❄️  Temperatur Minimum : {min_temp}")
    print(f"📉 Cooling Rate       : {cooling_rate}")
    print(f"🔄 Max Iterasi        : {max_iterations}")
    
    # Inisialisasi solusi awal (random)
    # Strategi: Coba beberapa solusi awal, pilih yang terbaik
    print("\n🎲 MENCOBA BEBERAPA SOLUSI AWAL...")
    best_initial = None
    best_initial_error = float('inf')
    
    for trial in range(5):
        trial_solution = np.random.uniform(-15, 15, 8)
        trial_error = calculate_error(trial_solution)
        print(f"   Trial {trial+1}: Error = {trial_error:.2f}")
        if trial_error < best_initial_error:
            best_initial = trial_solution
            best_initial_error = trial_error
    
    current_solution = best_initial
    current_error = best_initial_error
    
    print(f"\n✓ Dipilih solusi awal terbaik dengan error: {current_error:.2f}")
    print("\n🎲 SOLUSI AWAL (Terbaik dari 5 trial):")
    print("-" * 70)
    for i, val in enumerate(current_solution, 1):
        print(f"X{i} = {val:8.4f}", end="  ")
        if i % 4 == 0:
            print()
    
    show_equation_details(current_solution)
    
    # Simpan solusi terbaik
    best_solution = current_solution.copy()
    best_error = current_error
    
    temperature = initial_temp
    iteration = 0
    
    accepted_better = 0
    accepted_worse = 0
    rejected = 0
    
    print("\n" + "="*70)
    print("TAHAP 4: PROSES ITERASI (Simulated Annealing)")
    print("="*70)
    print("\nMenampilkan detail 10 iterasi pertama, lalu progress setiap 1000 iterasi...\n")
    
    # Loop utama
    while temperature > min_temp and iteration < max_iterations:
        iteration += 1
        
        # Generate solusi tetangga
        neighbor, changed_idx, change_val = generate_neighbor(current_solution, temperature)
        neighbor_error = calculate_error(neighbor)
        
        # Hitung delta error
        delta_error = neighbor_error - current_error
        
        # Detail untuk 10 iterasi pertama
        if iteration <= 10:
            print(f"\n--- ITERASI {iteration} ---")
            print(f"🌡️  Temperature: {temperature:.2f}")
            print(f"🔧 Modifikasi: X{changed_idx+1} = {current_solution[changed_idx]:.4f} → {neighbor[changed_idx]:.4f} (Δ = {change_val:+.4f})")
            print(f"📊 Error: {current_error:.4f} → {neighbor_error:.4f} (Δ = {delta_error:+.4f})")
        
        # Keputusan: Terima atau Tolak
        accept = False
        reason = ""
        
        if delta_error < 0:
            # Solusi lebih baik
            accept = True
            reason = "✓ Lebih baik"
            accepted_better += 1
            
        else:
            # Solusi lebih buruk - terima dengan probabilitas
            probability = math.exp(-delta_error / temperature)
            random_val = random.random()
            
            if random_val < probability:
                accept = True
                reason = f"⚠ Eksplorasi (prob={probability:.4f} > rand={random_val:.4f})"
                accepted_worse += 1
            else:
                reason = f"✗ Ditolak (prob={probability:.4f} < rand={random_val:.4f})"
                rejected += 1
        
        if iteration <= 10:
            print(f"💡 Keputusan: {reason}")
        
        # Update solusi jika diterima
        if accept:
            current_solution = neighbor
            current_error = neighbor_error
            
            # Update best solution
            if current_error < best_error:
                best_solution = current_solution.copy()
                best_error = current_error
                if iteration <= 10 or iteration % 1000 == 0:
                    print(f"   ★ NEW BEST! Error = {best_error:.6f}")
        
        # Cooling down
        temperature *= cooling_rate
        
        # Progress setiap 1000 iterasi
        if iteration % 5000 == 0 and iteration > 10:
            print(f"\n📍 Iterasi {iteration:6d} | Temp: {temperature:10.6f} | Best Error: {best_error:12.6f} | Accept: {accepted_better+accepted_worse:4d} | Reject: {rejected:4d}")
            
            # Reset counter
            accepted_better = 0
            accepted_worse = 0
            rejected = 0
            
            # Early stopping jika sudah sangat bagus
            if best_error < 0.1:
                print(f"\n🎯 KONVERGENSI TERCAPAI! Error < 0.1 di iterasi {iteration}")
                break
    
    return best_solution, best_error, iteration

# ============================================================================
# TAHAP 5: JALANKAN DAN TAMPILKAN HASIL
# ============================================================================

# Jalankan algoritma
best_x, best_err, total_iter = simulated_annealing_detailed()

print("\n" + "="*70)
print("TAHAP 5: HASIL AKHIR")
print("="*70)
print(f"\n🏁 Total Iterasi: {total_iter}")
print(f"📉 Error Akhir: {best_err:.6f}\n")

print("🎯 SOLUSI YANG DITEMUKAN:")
print("-" * 70)
print(f"{'Variabel':<10} {'Hasil SA':<15} {'Solusi Asli':<15} {'Selisih':<15}")
print("-" * 70)
for i in range(8):
    diff = abs(best_x[i] - true_solution[i])
    status = "✓" if diff < 0.5 else "✗"
    print(f"X{i+1:<9} {best_x[i]:<15.4f} {true_solution[i]:<15} {diff:<15.4f} {status}")

# Tampilkan detail persamaan final
show_equation_details(best_x, show_all=True)

print("\n" + "="*70)
if best_err < 1:
    print("🎉 EXCELLENT! Solusi ditemukan dengan sangat akurat!")
elif best_err < 10:
    print("✅ GOOD! Solusi cukup baik dan dapat diterima!")
elif best_err < 100:
    print("⚠️  OK! Solusi lumayan, tapi bisa lebih baik jika dijalankan ulang.")
else:
    print("❌ Solusi belum optimal. Coba jalankan ulang atau sesuaikan parameter!")
print("="*70)

print("\n💡 TIPS:")
print("   - Jika hasilnya belum bagus, coba jalankan ulang (ada unsur random)")
print("   - Bisa ubah parameter: initial_temp, cooling_rate, atau max_iterations")
print("   - Setiap run bisa dapat hasil sedikit berbeda karena randomness")