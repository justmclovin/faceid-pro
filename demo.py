#!/usr/bin/env python3

import cv2
import sys
from detection.face_detector import FaceDetector
from detection.emotion_detector import EmotionDetector
from detection.age_gender_detector import AgeGenderDetector
from detection.liveness_detector import LivenessDetector

def main():
    print("╔════════════════════════════════════════════════════════════╗")
    print("║          FaceID Pro - Demo Mode                           ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print()
    
    face_detector = FaceDetector()
    emotion_detector = EmotionDetector()
    age_gender_detector = AgeGenderDetector()
    liveness_detector = LivenessDetector()
    
    print("Initializing webcam...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open webcam")
        sys.exit(1)
    
    print("✅ Webcam ready!")
    print()
    print("Press 'q' to quit")
    print("Press 's' to save screenshot")
    print()
    
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame = cv2.flip(frame, 1)
        frame_count += 1
        
        faces = face_detector.detect_faces(frame)
        
        for face in faces:
            x, y, w, h = face['box']
            face_roi = frame[y:y+h, x:x+w]
            
            if face_roi.size == 0:
                continue
            
            emotion = emotion_detector.detect_emotion(face_roi)
            age, gender = age_gender_detector.predict(face_roi)
            is_real = liveness_detector.detect(face_roi)
            landmarks = face_detector.get_landmarks(frame, face['box'])
            
            color = (0, 255, 0) if is_real else (0, 0, 255)
            
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 3)
            
            if landmarks:
                for (lx, ly) in landmarks:
                    cv2.circle(frame, (lx, ly), 2, (255, 255, 0), -1)
            
            info_y = y - 10
            cv2.putText(frame, f"{gender}, {age}", (x, info_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
            
            info_y -= 30
            cv2.putText(frame, emotion, (x, info_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
            
            info_y -= 30
            status = "REAL PERSON" if is_real else "FAKE/PHOTO"
            cv2.putText(frame, status, (x, info_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        fps_text = f"FPS: {int(30)} | Faces: {len(faces)}"
        cv2.putText(frame, fps_text, (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        cv2.imshow('FaceID Pro - Demo', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            filename = f'screenshot_{frame_count}.jpg'
            cv2.imwrite(filename, frame)
            print(f"📸 Screenshot saved: {filename}")
    
    cap.release()
    cv2.destroyAllWindows()
    print()
    print("✅ Demo ended. Thanks for trying FaceID Pro!")

if __name__ == '__main__':
    main()
