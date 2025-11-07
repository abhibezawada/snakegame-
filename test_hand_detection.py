# test_hand_detection.py

from hand_controller import HandController
import cv2

def test_hand_detection():
    cap = cv2.VideoCapture(0)
    controller = HandController(threshold=12, buffer_size=7)

    print("🎥 Running hand detection test. Press 'q' to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to read from webcam.")
            break

        direction, annotated_frame = controller.get_hand_direction(frame)

        if direction:
            print(f"👉 Detected direction: {direction}")

        cv2.imshow("Hand Detection", annotated_frame)

        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    test_hand_detection()