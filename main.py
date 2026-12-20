# Safe Radiation Dose & Biologically Effective Dose (BED) Calculator
# Developed by: Mahmoud Sayed Hussein

def calculate_radiation_metrics(sessions, dose_per_session, alpha_beta_ratio):
    total_dose = sessions * dose_per_session
    # Biologically Effective Dose (BED) formula used in Radiobiology
    bed = total_dose * (1 + (dose_per_session / alpha_beta_ratio))
    return total_dose, bed

def evaluate_dna_safety(total_dose):
    if 50.0 <= total_dose <= 60.0:
        return "SAFE (Optimal range to minimize healthy DNA mutation risk) ✅"
    elif total_dose < 50.0:
        return "SUB-THERAPEUTIC (Dose may be too low for effective treatment) ⚠️"
    else:
        return "HIGH RISK / NOT SAFE (High risk of severe DNA double-strand breaks) ❌"

print("=== Safe Radiation Dose & Radiobiology Calculator ===")
try:
    sessions = int(input("Enter number of sessions (n): "))
    dose_per_session = float(input("Enter dose per session in Gy (d): "))
    print("\nSelect Tissue Type for Alpha/Beta Ratio:")
    print("1. Tumor / Early-responding tissue (alpha/beta = 10 Gy)")
    print("2. Normal / Late-responding tissue (alpha/beta = 3 Gy)")
    choice = input("Enter 1 or 2: ")
    
    alpha_beta = 10.0 if choice == "1" else 3.0
    
    total_dose, bed = calculate_radiation_metrics(sessions, dose_per_session, alpha_beta)
    safety_status = evaluate_dna_safety(total_dose)
    
    print("\n--- Clinical & Biological Results ---")
    print(f"Total Physical Dose: {total_dose:.2f} Gy")
    print(f"Biologically Effective Dose (BED): {bed:.2f} Gy")
    print(f"DNA Safety Assessment: {safety_status}")
except ValueError:
    print("Invalid input! Please enter numeric values only.")
