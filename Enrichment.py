# =========================
# Imports
# =========================
import pandas as pd
from Bio import Entrez

# =========================
# Configuration
# =========================
INPUT_CSV = "leads.csv"
OUTPUT_CSV = "ranked_leads.csv"

Entrez.email = "your_email@example.com"  # REQUIRED

BIOTECH_HUBS = [
    "boston", "cambridge", "bay area",
    "basel", "london", "oxford",
    "san francisco", "san diego"
]

# =========================
# Load Data
# =========================
df = pd.read_csv(INPUT_CSV)

# Normalize column names
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

# Expected columns now:
# full_name, job_title, location, company_name, company_domain, linkedin_profile

# =========================
# Role Score
# =========================
def role_score(title):
    if pd.isna(title):
        return 0
    t = title.lower()
    if any(k in t for k in ["director", "head", "vp"]):
        return 30
    if any(k in t for k in ["toxicology", "safety", "preclinical"]):
        return 20
    return 5

df["role_score"] = df["job_title"].apply(role_score)

# =========================
# Location Score
# =========================
def location_score(location):
    if pd.isna(location):
        return 0
    l = location.lower()
    return 10 if any(h in l for h in BIOTECH_HUBS) else 0

df["location_score"] = df["location"].apply(location_score)

# =========================
# Scientific Intent (PubMed)
# =========================
def pubmed_score(name):
    try:
        handle = Entrez.esearch(
            db="pubmed",
            term=f"{name}[Author]",
            retmax=3
        )
        record = Entrez.read(handle)
        return 40 if int(record["Count"]) > 0 else 0
    except Exception:
        return 0

df["scientific_score"] = df["full_name"].apply(pubmed_score)

# =========================
# Final Probability Score
# =========================
df["probability_score"] = (
    df["role_score"]
    + df["location_score"]
    + df["scientific_score"]
).clip(0, 100)

# =========================
# Rank & Save
# =========================
df = df.sort_values("probability_score", ascending=False)
df.to_csv(OUTPUT_CSV, index=False)

print("✅ Ranked leads saved to ranked_leads.csv")
