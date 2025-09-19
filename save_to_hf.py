#!/usr/bin/env python3
"""
Kalshi Data Upload to Hugging Face Hub
=====================================

This script converts CSV files from the data folder into Hugging Face datasets
and uploads them to separate repositories on the Hugging Face Hub.

Requirements:
- huggingface_hub
- datasets
- pandas
- python-dotenv

Usage:
    python save_to_hf.py
"""

import os
import pandas as pd
from datasets import Dataset, DatasetDict
from huggingface_hub import HfApi, create_repo
from dotenv import load_dotenv
import json
from datetime import datetime

# Load environment variables
load_dotenv()

def get_hf_token():
    """Get Hugging Face token from environment variables"""
    token = os.getenv("HF_TOKEN")
    if not token:
        raise ValueError("HF_TOKEN not found in environment variables. Please set it in your .env file")
    return token

def load_csv_files():
    """Load CSV files from the data folder"""
    data_folder = "data"
    
    # Check if data folder exists
    if not os.path.exists(data_folder):
        raise FileNotFoundError(f"Data folder '{data_folder}' not found")
    
    # Load markets data
    markets_path = os.path.join(data_folder, "markets_dataframe.csv")
    if not os.path.exists(markets_path):
        raise FileNotFoundError(f"Markets CSV not found at {markets_path}")
    
    print("Loading markets data...")
    markets_df = pd.read_csv(markets_path)
    print(f"✓ Loaded markets data: {markets_df.shape[0]} rows × {markets_df.shape[1]} columns")
    
    # Load betting data
    betting_path = os.path.join(data_folder, "betting_dataframe.csv")
    if not os.path.exists(betting_path):
        raise FileNotFoundError(f"Betting CSV not found at {betting_path}")
    
    print("Loading betting data...")
    betting_df = pd.read_csv(betting_path)
    print(f"✓ Loaded betting data: {betting_df.shape[0]} rows × {betting_df.shape[1]} columns")
    
    return markets_df, betting_df

def create_datasets(markets_df, betting_df):
    """Convert DataFrames to Hugging Face datasets"""
    print("\nConverting to Hugging Face datasets...")
    
    # Convert to Hugging Face datasets
    markets_dataset = Dataset.from_pandas(markets_df, preserve_index=False)
    betting_dataset = Dataset.from_pandas(betting_df, preserve_index=False)

    print(f"✓ Created markets dataset: {len(markets_dataset)} rows")
    print(f"✓ Created betting dataset: {len(betting_dataset)} rows")
    
    # Create separate datasets for each data type
    markets_dataset_dict = DatasetDict({
        "train": markets_dataset  # Using 'train' as the default split name
    })
    
    betting_dataset_dict = DatasetDict({
        "train": betting_dataset  # Using 'train' as the default split name
    })
    
    return markets_dataset_dict, betting_dataset_dict

def create_dataset_card(dataset_type="markets"):
    """Create a dataset card with information about the data"""
    if dataset_type == "markets":
        title = "Kalshi Prediction Markets - Market Metadata"
        description = "Metadata for prediction markets that have settled with defined outcomes"
        size_info = "~10,000 markets"
        columns_info = "Market metadata including title, ticker, result, volume, etc."
    else:
        title = "Kalshi Prediction Markets - Trading Data"
        description = "Individual trade records for all qualifying markets"
        size_info = "~5 million trades"
        columns_info = "Trade details including price, volume, timestamp, market ticker, etc."
    
    card_content = f"""---
license: mit
task_categories:
- other
language:
- en
tags:
- prediction-markets
- kalshi
- betting
- trading
- economics
size_categories:
- 1M<n<10M
---

# {title}

## Dataset Description

{description} from Kalshi prediction markets, collected from August 2023 to August 2025.

## Dataset Structure

- **Description**: {description}
- **Filtering Criteria**: 
  - Status: "settled" (completed markets)
  - Trading Volume: > $10,000
  - Time Range: August 2023 - August 2025
- **Size**: {size_info}
- **Columns**: {columns_info}

## Data Collection Process

1. **Rate Limiting**: 0.05s delays between API calls (20 requests/second limit)  
2. **Market Filtering**: Settled markets with >$10K trading volume  
3. **Trade Extraction**: Every single trade for each qualifying market  
4. **Time Period**: 2 years of data (Aug 2023 - Aug 2025)  

## Usage

```python
from datasets import load_dataset

# Load the dataset
dataset = load_dataset("thomaswmitch/kalshi-prediction-markets-{dataset_type}")

# Access the data
data = dataset["train"]
```

## Related Datasets

- **Markets Metadata**: [thomaswmitch/kalshi-prediction-markets-markets](https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-markets)
- **Trading Data**: [thomaswmitch/kalshi-prediction-markets-betting](https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-betting)

## Citation

```bibtex
@dataset{{kalshi_prediction_markets_{dataset_type}_2025,
  title   = {{Kalshi Prediction Markets Dataset - {dataset_type.title()}}},
  author  = {{Mitchell, Thomas and Grainger, Will and Cunniff, Sean}},
  year    = {{2025}},
  url     = {{https://huggingface.co/datasets/thomaswmitch/kalshi-prediction-markets-{dataset_type}}},
  note    = {{Kalshi prediction markets data, filtered to settled, high-volume markets between Aug 2023 and Aug 2025.}}
}}
```
"""
    return card_content


def upload_to_huggingface(markets_dataset_dict, betting_dataset_dict, hf_token, base_repo_name="thomaswmitch/kalshi-prediction-markets"):
    """Upload datasets to separate Hugging Face repositories"""
    api = HfApi(token=hf_token)
    
    # Create separate repositories for markets and betting data
    markets_repo = f"{base_repo_name}-markets"
    betting_repo = f"{base_repo_name}-betting"
    
    print(f"\nUploading to separate Hugging Face repositories...")
    print(f"Markets repository: {markets_repo}")
    print(f"Betting repository: {betting_repo}")
    
    # Upload markets dataset
    try:
        print("\nUploading markets dataset...")
        create_repo(repo_id=markets_repo, token=hf_token, repo_type="dataset", exist_ok=True)
        
        # Create and upload README for markets
        markets_readme = create_dataset_card("markets")
        with open("README_markets.md", "w", encoding="utf-8") as f:
            f.write(markets_readme)
        
        markets_dataset_dict.push_to_hub(
            repo_id=markets_repo,
            token=hf_token,
            private=False
        )
        print(f"✓ Markets dataset uploaded to: {markets_repo}")
    except Exception as e:
        print(f"❌ Markets upload failed: {e}")
        raise
    
    # Upload betting dataset
    try:
        print("\nUploading betting dataset...")
        create_repo(repo_id=betting_repo, token=hf_token, repo_type="dataset", exist_ok=True)
        
        # Create and upload README for betting
        betting_readme = create_dataset_card("betting")
        with open("README_betting.md", "w", encoding="utf-8") as f:
            f.write(betting_readme)
        
        betting_dataset_dict.push_to_hub(
            repo_id=betting_repo,
            token=hf_token,
            private=False
        )
        print(f"✓ Betting dataset uploaded to: {betting_repo}")
    except Exception as e:
        print(f"❌ Betting upload failed: {e}")
        raise
    
    print(f"\n🔗 View datasets at:")
    print(f"  Markets: https://huggingface.com/datasets/{markets_repo}")
    print(f"  Betting: https://huggingface.com/datasets/{betting_repo}")

def main():
    """Main function to orchestrate the upload process"""
    print("="*60)
    print("KALSHI DATA UPLOAD TO HUGGING FACE HUB")
    print("="*60)
    
    try:
        # Get Hugging Face token
        hf_token = get_hf_token()
        print("✓ Hugging Face token loaded")
        
        # Load CSV files
        markets_df, betting_df = load_csv_files()
        
        # Create datasets
        markets_dataset_dict, betting_dataset_dict = create_datasets(markets_df, betting_df)
        
        # Upload to Hugging Face
        upload_to_huggingface(markets_dataset_dict, betting_dataset_dict, hf_token)
        
        print("\n" + "="*60)
        print("✅ UPLOAD COMPLETED SUCCESSFULLY!")
        print("="*60)
        print(f"📊 Markets: {len(markets_dataset_dict['train']):,} records")
        print(f"📈 Betting: {len(betting_dataset_dict['train']):,} records")
        print(f"🔗 Markets URL: https://huggingface.com/datasets/thomaswmitch/kalshi-prediction-markets-markets")
        print(f"🔗 Betting URL: https://huggingface.com/datasets/thomaswmitch/kalshi-prediction-markets-betting")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())