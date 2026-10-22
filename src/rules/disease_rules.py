def detect_blight_leaf(model_pred, confidence=0.7):
    """
    Ví dụ: luật đơn giản dựa vào dự đoán model
    model_pred: kết quả model (dictionary hoặc class)
    confidence: ngưỡng
    """
    if isinstance(model_pred, dict):
        # Nếu model trả ra xác suất cho từng class
        for k, v in model_pred.items():
            if k.lower() == 'blight' and v >= confidence:
                return True
    else:
        # Nếu model trả ra class
        return model_pred.lower() == 'blight'
    return False

def detect_rust_leaf(model_pred, confidence=0.7):
    if isinstance(model_pred, dict):
        for k, v in model_pred.items():
            if k.lower() == 'rust' and v >= confidence:
                return True
    else:
        return model_pred.lower() == 'rust'
    return False

def detect_not_tomato_leaf(model_pred, confidence=0.7):
    if isinstance(model_pred, dict):
        for k, v in model_pred.items():
            if k.lower() == 'not_tomato' and v >= confidence:
                return True
    else:
        return model_pred.lower() == 'not_tomato'
    return False

def detect_disease(model_pred, classes=['Blight','Rust','Mildew','Healthy','Not_Tomato']):
    """
    Kết hợp luật nhiều loại bệnh
    """
    for disease in classes:
        func_name = f"detect_{disease.lower()}_leaf"
        func = globals().get(func_name)
        if func and func(model_pred):
            return disease
    return "Unknown"
