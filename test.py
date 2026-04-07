import sys

print("🔍 PYTHON INFO")
print("Python Executable:", sys.executable)
print("Python Version:", sys.version)
print("-" * 50)

# Check OpenCV
try:
    import cv2
    print("✅ OpenCV Installed")
    print("OpenCV Version:", cv2.__version__)
except Exception as e:
    print("❌ OpenCV ERROR:", e)

print("-" * 50)

# Check MediaPipe
try:
    import mediapipe as mp
    print("✅ MediaPipe Installed")
    print("MediaPipe Version:", mp.__version__)
    
    print("\n📦 Available attributes in mediapipe:")
    print(dir(mp))

    if "solutions" in dir(mp):
        print("\n✅ OLD API (mp.solutions) AVAILABLE")
    else:
        print("\n❌ OLD API (mp.solutions) NOT AVAILABLE")

    if "tasks" in dir(mp):
        print("⚠️ NEW API (mp.tasks) DETECTED")

except Exception as e:
    print("❌ MediaPipe ERROR:", e)

print("-" * 50)

# Test Hands Module
try:
    import mediapipe as mp

    if "solutions" in dir(mp):
        mpHands = mp.solutions.hands
        hands = mpHands.Hands()
        print("✅ Hands Module Working (OLD API)")
    else:
        print("❌ Hands Module NOT AVAILABLE (solutions missing)")

except Exception as e:
    print("❌ Hands Module ERROR:", e)

print("-" * 50)

# Test Camera
try:
    import cv2

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Camera NOT accessible")
    else:
        print("✅ Camera Accessible")

    cap.release()

except Exception as e:
    print("❌ Camera ERROR:", e)

print("-" * 50)

print("🏁 TEST COMPLETE")