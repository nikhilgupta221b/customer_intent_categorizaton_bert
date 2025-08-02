from training.preprocess import load_and_preprocess_data
from training.fine_tune import fine_tune_model

def run_training_pipeline():
    """
    Orchestrator script for the one-time training.
    """
    print("--- Starting Phase 1: Model Training ---")

    # 1. Preprocess Data
    print("Step 1: Loading and preprocessing data...")
    dataset_dict, id2label, label2id = load_and_preprocess_data()
    print("Data preprocessing complete.")

    # 2. Fine-Tune Model
    print("Step 2: Starting model fine-tuning...")
    fine_tune_model(dataset_dict, id2label, label2id)
    print("Model fine-tuning and saving complete.")
    
    print("--- Training Pipeline Finished Successfully! ---")

if __name__ == "__main__":
    run_training_pipeline()