#include <Arduino.h>

const int trigPin = 7;
const int echoPin = 6;

unsigned long handStartTime = 0;
bool isHandPresent = false;
bool holdTriggered = false;

// --- ADJUSTABLE SETTINGS ---
const int DIST_THRESHOLD = 25;  // Max distance in cm
const int HOLD_TIME = 3000;     // 3 Seconds for Full AI
const int WAVE_MAX = 1500;      // Under 1.5s is a Wave
const int DEBOUNCE_MS = 200;    // Ignore sensor glitches shorter than 0.2s

unsigned long lastSeenTime = 0;

void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
}

void loop() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  long duration = pulseIn(echoPin, HIGH, 26000);
  int distance = duration * 0.034 / 2;

  bool detectingNow = (distance > 2 && distance < DIST_THRESHOLD);

  if (detectingNow) {
    lastSeenTime = millis();
    if (!isHandPresent) {
      handStartTime = millis();
      isHandPresent = true;
      holdTriggered = false;
    }

    // Check for HOLD
    if (!holdTriggered && (millis() - handStartTime > HOLD_TIME)) {
      Serial.println("HOLD");
      holdTriggered = true;
    }
  } 
  else {
    // Only "release" if the hand has been gone longer than the debounce period
    if (isHandPresent && (millis() - lastSeenTime > DEBOUNCE_MS)) {
      unsigned long durationOfGesture = millis() - handStartTime - DEBOUNCE_MS;

      if (!holdTriggered && durationOfGesture < WAVE_MAX && durationOfGesture > 100) {
        Serial.println("WAVE");
      }
      
      isHandPresent = false;
      holdTriggered = false;
    }
  }
  delay(50); 
}