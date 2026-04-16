import joblib

try:
    print("Loading models...")
    model = joblib.load("eeg_model.pkl")
    selector = joblib.load("selector.pkl")
    le = joblib.load("label_encoder.pkl")
    
    print("\n--- Model Details ---")
    print(f"Model Type: {type(model)}")
    if hasattr(model, "n_features_in_"):
        print(f"Features expected by model: {model.n_features_in_}")
        
    print("\n--- Selector Details ---")
    print(f"Selector Type: {type(selector)}")
    if hasattr(selector, "n_features_in_"):
        print(f"Features expected by selector: {selector.n_features_in_}")
    if hasattr(selector, "get_support"):
        print(f"Features mapped (bool mask): {selector.get_support()}")
        
    print("\n--- Label Encoder Details ---")
    print(f"Label Encoder Type: {type(le)}")
    if hasattr(le, "classes_"):
        print(f"Classes: {le.classes_}")
except Exception as e:
    print(f"Error inspecting models: {e}")
