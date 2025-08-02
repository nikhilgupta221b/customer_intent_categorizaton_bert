from db.connection import get_db_connection

def fetch_new_queries():
    """ Fetches all rows from the customer_queries table that have not yet been processed. """
    conn = get_db_connection()
    if not conn:
        return []

    cursor = conn.cursor(dictionary=True)
    query = "SELECT id, query_text FROM customer_queries WHERE processed = FALSE"
    cursor.execute(query)
    queries = cursor.fetchall()
    cursor.close()
    conn.close()
    return queries

def store_predictions(predictions):
    """ Store the list of predictions back into the query_predictions database table. """
    if not predictions:
        return

    conn = get_db_connection()
    if not conn:
        return

    cursor = conn.cursor()
    
    # Insert new predictions
    insert_query = "INSERT INTO query_predictions (original_query_id, query_text, predicted_intent) VALUES (%s, %s, %s)"
    prediction_data = [(p['id'], p['query_text'], p['predicted_intent']) for p in predictions]
    cursor.executemany(insert_query, prediction_data)

    # Mark original queries as processed
    processed_ids = [p['id'] for p in predictions]
    update_query = "UPDATE customer_queries SET processed = TRUE WHERE id IN ({})".format(','.join(['%s'] * len(processed_ids)))
    cursor.execute(update_query, processed_ids)

    conn.commit()
    cursor.close()
    conn.close()
    print(f"Successfully stored {len(predictions)} predictions and marked queries as processed.")