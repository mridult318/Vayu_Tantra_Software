# Vayu Tantra  
### A Computational Wind Load Analysis Engine Based on IS 875 (Part 3)

---

## Abstract

**Vayu Tantra** is a Python-based computational framework developed to perform wind load analysis on buildings in accordance with IS 875 (Part 3).  

The project formalizes standard codal procedures into a transparent, modular, and reproducible computational workflow. It is designed to reduce manual effort, improve consistency, and serve as a foundation for research in computational structural engineering.

---

## Problem Statement

Wind load evaluation in structural engineering is often:

- Manual or semi-manual  
- Time-consuming and error-prone  
- Difficult to scale across multiple design iterations  

While tools such as ETABS and STAAD exist, they:

- Lack transparency in intermediate calculations  
- Are not optimized for codal exploration or learning  
- Offer limited flexibility for customization  

Vayu Tantra addresses these limitations by providing a lightweight, engineer-controlled computational alternative.

---

## Theoretical Framework

The implementation is based on IS 875 (Part 3): Wind Loads on Structures.

### Design Wind Speed

Vz = Vb × k1 × k2 × k3 × k4  

### Wind Pressure

Pz = 0.6 × Vz²  

### Wind Force

F = (Cpe − Cpi) × Pz × A  

Where:

- Vb → Basic wind speed  
- k1 → Risk coefficient  
- k2 → Terrain, height, and structure size factor  
- k3 → Topography factor  
- k4 → Importance factor  
- Cpe → External pressure coefficient  
- Cpi → Internal pressure coefficient  
- A → Projected area  

---

## Project Structure

---

## Architecture

The project follows a modular architecture:

- Engine layer → Core computations  
- Model layer → Structural representations  
- Data layer → Codal values (JSON format)  
- Utility layer → Shared mathematical functions  

This separation ensures maintainability, clarity, and scalability.

---

## Methodology

1. Define building parameters  
2. Compute wind factors (k1, k2, k3, k4)  
3. Generate height-wise wind profile  
4. Assign pressure coefficients (Cpe, Cpi)  
5. Calculate storey-wise wind forces  

---

## Sample Output

---

## Input Parameters

- Building height  
- Plan dimensions  
- Storey height  
- Basic wind speed (Vb)  
- Terrain category (1–4)  
- Structure class (A/B/C)  
- Opening condition  

---

## Validation

- Compare with manual IS 875 calculations  
- Cross-check with ETABS / STAAD  
- Test across different terrains and heights  

---

## Limitations

- Static wind analysis only  
- Simplified Cp datasets  
- Regular geometry assumption  
- No dynamic or gust factor effects  

---

## Future Scope

- Gust factor method  
- Tall building analysis  
- CFD integration  
- Visualization tools  
- Software integrations (ETABS / STAAD)  

---

## Installation

```bash
git clone <your-repo-url>
cd vayu_tantra
python main.py


---

If you want next upgrade, I can:
- Add **badges (build, license, version)** → makes it look more “GitHub mature”  
- Add **real validation case study table** → this is what actually impresses professors  
- Or help you write a **LinkedIn + GitHub project showcase post** 