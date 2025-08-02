from inference.classifier import IntentClassifier
from db.query_service import fetch_new_queries, store_predictions
import time

def run_inference_pipeline():
    """
    Main script to run a one-time classification of new queries.
    """
    print("--- Starting Phase 2: Inference on New Queries ---")

    # 1. Load Custom Model
    print("Step 1: Loading fine-tuned model...")
    classifier = IntentClassifier()
    print("Model loaded successfully.")

    # 2. Fetch New Queries
    print("\nStep 2: Fetching new queries from the database...")
    new_queries = fetch_new_queries()

    if not new_queries:
        print("No new queries to process. Exiting.")
        return # Exit the function if no new queries

    print(f"Found {len(new_queries)} new queries to classify.")
    
    # 3. Classify and Store
    print("Step 3: Classifying queries and storing predictions...")
    predictions_to_store = []
    for query_data in new_queries:
        # Pass the text to the classifier
        predicted_intent = classifier.predict(query_data['query_text'])
        
        predictions_to_store.append({
            "id": query_data['id'],
            "query_text": query_data['query_text'],
            "predicted_intent": predicted_intent
        })
        print(f"  - Query: '{query_data['query_text']}' -> Intent: '{predicted_intent}'")
    
    # Store results in the database
    store_predictions(predictions_to_store)
    print("\nInference run complete.") # Added confirmation

if __name__ == "__main__":
    run_inference_pipeline() # Directly call the function