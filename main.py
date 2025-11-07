# main.py

from snake_game import game_loop
from hand_controller import HandController
import pygame
import cv2
import threading
import queue

# Shared global variable for latest frame
latest_frame = None

def run_hand_controller(q):
    cap = cv2.VideoCapture(0)
    controller = HandController(threshold=12, buffer_size=7)

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            direction, annotated_frame = controller.get_hand_direction(frame)
            global latest_frame
            latest_frame = annotated_frame  # Save frame to display in main thread

            if direction:
                q.put(direction)

            cv2.imshow("Gesture Feed", annotated_frame)
            if cv2.waitKey(1) == ord('q'):
                break

    except Exception as e:
        print(f"Error in hand detection thread: {e}")

    finally:
        cap.release()
        cv2.destroyAllWindows()

def show_camera_feed():
    try:
        while True:
            global latest_frame
            if latest_frame is not None:
                cv2.imshow("Gesture Feed", latest_frame)
                if cv2.waitKey(1) == ord('q'):
                    break
    except Exception as e:
        print(f"Error in camera feed thread: {e}")

if __name__ == "__main__":
    # Create communication queue
    direction_queue = queue.Queue()

    # Start hand detection thread
    hand_thread = threading.Thread(target=run_hand_controller, args=(direction_queue,))
    hand_thread.daemon = True
    hand_thread.start()

    # Start camera feed in main thread
    display_thread = threading.Thread(target=show_camera_feed)
    display_thread.daemon = True
    display_thread.start()

    # Run the game
    try:
        game_loop(direction_queue)
    except Exception as e:
        print(f"Error in game loop: {e}")
    finally:
        pygame.quit()