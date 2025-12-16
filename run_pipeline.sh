#!/bin/bash

# =========================
# Config
# =========================
ENV_NAME="lead_scoring"
ENV_FILE="environment.yml"
ENRICH_SCRIPT="Enrichment.py"
DASHBOARD_SCRIPT="dashboard.py"

echo "🚀 Starting Lead Scoring Pipeline..."

# =========================
# Check for conda
# =========================
if ! command -v conda &> /dev/null
then
    echo "❌ Conda not found. Please install Anaconda or Miniconda."
    exit 1
fi

# =========================
# Create env if not exists
# =========================
if conda info --envs | grep -q "$ENV_NAME"; then
    echo "✅ Conda environment '$ENV_NAME' already exists."
else
    echo "📦 Creating conda environment..."
    conda env create -f $ENV_FILE
fi

# =========================
# Activate environment
# =========================
echo "🔌 Activating environment..."
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate $ENV_NAME

# =========================
# Run enrichment
# =========================
echo "🧪 Running enrichment & scoring..."
python $ENRICH_SCRIPT

if [ $? -ne 0 ]; then
    echo "❌ Enrichment script failed."
    exit 1
fi

# =========================
# Launch dashboard
# =========================
echo "📊 Launching Streamlit dashboard..."
streamlit run $DASHBOARD_SCRIPT
