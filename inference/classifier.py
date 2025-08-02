# inference/classifier.py
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from config import settings

class IntentClassifier:
    """ Loads the FINE-TUNED model and runs prediction. """
    def __init__(self):
        self.device = "mps" if torch.backends.mps.is_available() else "cpu"
        print(f"Classifier using device: {self.device}")
        
        # Load the fine-tuned model and tokenizer from the local directory
        self.tokenizer = AutoTokenizer.from_pretrained(settings.FINE_TUNED_MODEL_PATH)
        self.model = AutoModelForSequenceClassification.from_pretrained(
            settings.FINE_TUNED_MODEL_PATH
        ).to(self.device)
        self.model.eval() # Set model to evaluation mode

    def predict(self, text: str) -> str:
        """ Predicts the intent for a single text query. """
        # The classifier tokenizes the text and uses the fine-tuned model to predict the intent
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, padding=True).to(self.device)

        with torch.no_grad():
            logits = self.model(**inputs).logits
        
        predicted_id = torch.argmax(logits, dim=-1).item()
        
        # Convert the predicted ID back to a human-readable text label
        predicted_label = self.model.config.id2label[predicted_id]
        
        return predicted_label