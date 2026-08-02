import cv2
import pytesseract

def process_image_to_text(image_path):
    print("Ingesting image data...")
    raw_image = cv2.imread(image_path)
    
    if raw_image is None:
        print(f"Error: Could not find or open the image at '{image_path}'")
        return None, 0

    # Baseline required image pre-processing steps
    print("Applying grayscale conversion...")
    gray_image = cv2.cvtColor(raw_image, cv2.COLOR_BGR2GRAY)

    print("Applying Gaussian Blur...")
    blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)

    print("Applying Adaptive Thresholding (Otsu's Method)...")
    _, threshold_image = cv2.threshold(
        blurred_image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    print("Extracting detailed data layout blocks...")
    custom_config = r'--psm 11'
    
    # Extract detailed structural information including positions and confidences
    data = pytesseract.image_to_data(threshold_image, config=custom_config, output_type=pytesseract.Output.DICT)
    
    clean_words = []
    total_confidence = 0
    valid_word_count = 0
    
    # Loop through every piece of detected text to apply the milestone filter
    for i in range(len(data['text'])):
        word = data['text'][i].strip()
        confidence = int(data['conf'][i])
        
        # Filter out empty space detections (-1) and meaningless low-confidence gibberish noise
        if confidence > 40 and len(word) > 1:
            clean_words.append(word)
            total_confidence += confidence
            valid_word_count += 1

    # Calculate the targeted benchmark score using the cleaned data metrics
    avg_confidence = total_confidence / valid_word_count if valid_word_count > 0 else 0
    
    # Reconstruct a clean text string layout from the filtered items
    extracted_text = " ".join(clean_words)

    # Save validation image for Visual Confirmation
    cv2.imwrite("pre_processed_output.png", threshold_image)
    
    return extracted_text, avg_confidence

if __name__ == "__main__":
    target_image = "sample_text.png" 
    
    text_output, confidence_score = process_image_to_text(target_image)
    
    if text_output:
        print("\n" + "="*20 + " ACCURACY BENCHMARK " + "="*20)
        print(f"System Validation Confidence: {confidence_score:.2f}%")
        
        # Apply the Gatekeeper Rule: 80% Threshold
        if confidence_score >= 80.0:
            print("Status: PASSED [Confidence meets the absolute minimum standard]")
        else:
            print("Status: FAILED [Confidence falls below 80% threshold]")
            
        print("\n" + "="*20 + " CLEANED EXTRACTED TEXT " + "="*20)
        print(text_output)
        print("="*56)