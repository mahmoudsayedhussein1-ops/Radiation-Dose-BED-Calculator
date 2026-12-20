# Safe Radiation Dose & Biologically Effective Dose (BED) Calculator

**Author:** Mahmoud Sayed Hussein  
**Field of Interest:** Molecular Biology, Genetics, Radiobiology & Bioinformatics  

## Overview
This computational tool calculates both the **Total Physical Radiation Dose** and the **Biologically Effective Dose (BED)** for radiotherapy regimens. It evaluates whether the prescribed regimen falls within standard safe clinical thresholds to protect healthy cellular DNA from radiation-induced mutations.

## Biological & Genetic Significance
Ionizing radiation directly impacts cellular DNA, causing single-strand and double-strand breaks (DSBs). While radiotherapy aims to destroy malignant cells, excessive radiation doses can induce severe genetic mutations and toxicity in surrounding healthy tissues. By integrating the **Linear-Quadratic (LQ) Model** ($\alpha/\beta$ ratio), this tool estimates the biological impact of radiation on both tumor tissues and normal healthy tissues.

## Features
- **Interactive Clinical Input:** Accepts custom session counts ($n$) and fractional doses ($d$ in Gray).
- **Biologically Effective Dose (BED) Modeling:** Computes BED using the standard radiobiological formula:
  $$\text{BED} = n \cdot d \left(1 + \frac{d}{\alpha/\beta}\right)$$
- **DNA Safety Assessment:** Evaluates the total dose against standard therapeutic safety ranges (50–60 Gy).

## Example Output
- **Sessions ($n$):** 28
- **Dose per session ($d$):** 2.0 Gy
- **Tissue Type:** Tumor ($\alpha/\beta = 10\text{ Gy}$)
- **Total Physical Dose:** 56.00 Gy
- **Biologically Effective Dose (BED):** 67.20 Gy
- **Status:** SAFE (Optimal range to minimize healthy DNA mutation risk) ✅

## How to Run
1. Ensure Python 3 is installed on your device.
2. Run `python main.py` in your terminal or any Python IDE.
3. Follow the on-screen prompts to enter session details.

## Scientific References
- Fowler, J. F. (1989). *The linear-quadratic formula and progress in fractionated radiotherapy*. The British Journal of Radiology.
- International Commission on Radiation Units and Measurements (ICRU) Guidelines.

## Disclaimer
*This software is developed strictly for educational and bioinformatics research purposes and should not replace professional medical advice.*
