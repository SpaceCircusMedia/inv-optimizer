import logging
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

# Set up logging so pipeline progress is visible
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

def run_pipeline():
    """Main execution entry point for the data pipeline."""
    logging.info("Starting Data Pipeline Execution...")
    
    # 1. Extract
    logging.info("Extracting raw data...")
    raw_df = extract_data()
    
    # 2. Transform
    logging.info("Transforming data models...")
    clean_df = transform_data(raw_df)
    
    # 3. Load
    logging.info("Loading transformed data into warehouse...")
    load_data(clean_df)
    
    logging.info("Pipeline Execution Completed Successfully!")

if __name__ == "__main__":
    run_pipeline()
