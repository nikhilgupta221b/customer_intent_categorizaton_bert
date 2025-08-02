# Customer Query Intent Identifier

This project is a **Customer Query Intent Identifier**. Its main goal is to automatically figure out what a customer wants when they send a message to support. For example, if a customer asks "Where is my order?", the system will understand their intent is "track order".

## Process Followed

The project follows a standard Natural Language Processing (NLP) pipeline:

1.  **Data Preparation**: I started with a labeled dataset of customer queries, which included 27 different intent categories (like `cancel_order`, `payment_issue`, `track_refund`, etc.). This data was preprocessed to prepare it for training.
2.  **Model Fine-Tuning**: I took a pre-trained language model and fine-tuned it specifically for these customer support queries. This process teaches the model the nuances of customer service language and how to map queries to the correct intents.
3.  **Inference**: After fine-tuning, the model is ready to classify new, unseen customer queries. It takes a query, predicts its intent, and this prediction can then be used for analysis or to route the query to the right department.

## Model Used

For this project, I used **DistilBERT (`distilbert-base-uncased`)**. I chose DistilBERT because it offers a great balance between strong performance and efficiency (it's faster and smaller than other similar models), which is important for a real-time system.

## Performance

The model achieved excellent results:

* **Training Accuracy**: $99.3\%$
* **Real-time Prediction Accuracy**: Out of $27$ test queries, $21$ were correctly identified, which is $77.8\%$.