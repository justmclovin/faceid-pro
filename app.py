from flask import Flask, render_template, Response, request, jsonify
import cv2
import numpy as np
from detection.face_detector import FaceDetector
from detection.emotion_detector import EmotionDetector
from detection.age_gender_detector import AgeGenderDetector
from detection.liveness_detector import LivenessDetector
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'faceid-pro-2026'

face_detector = FaceDetector()
emotion_detector = EmotionDetector()
age_gender_detector = AgeGenderDetector()
liveness_detector = LivenessDetector()

camera = None

def get_camera():
    global camera
    if camera is None:
        camera = cv2.VideoCapture(0)
    return camera

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), 
                    mimetype='multipart/x-mixed-replace; boundary=frame')

def generate_frames():
    cam = get_camera()
    
    while True:
        success, frame = cam.read()
        if not success:
            break
        
        frame = cv2.flip(frame, 1)
        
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
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            
            if landmarks:
                for (lx, ly) in landmarks:
                    cv2.circle(frame, (lx, ly), 1, (255, 255, 0), -1)
            
            label = f"{gender}, {age}y"
            cv2.putText(frame, label, (x, y-40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
            
            cv2.putText(frame, emotion, (x, y-20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
            
            status = "REAL" if is_real else "FAKE"
            cv2.putText(frame, status, (x, y-60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/api/stats')
def get_stats():
    cam = get_camera()
    success, frame = cam.read()
    
    if not success:
        return jsonify({'error': 'Camera not available'})
    
    faces = face_detector.detect_faces(frame)
    
    stats = {
        'faces_detected': len(faces),
        'timestamp': 'live'
    }
    
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
